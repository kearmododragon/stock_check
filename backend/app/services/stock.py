from datetime import datetime, timezone

from fastapi import HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.stock_item import StockItem
from app.models.stock_log import StockLog
from app.schemas.stock import StockItemCreate, StockItemUpdate


def list_stock_items(db: Session) -> list[StockItem]:
    stmt = select(StockItem).order_by(StockItem.name.asc(), StockItem.id.asc())
    return list(db.scalars(stmt).all())


def get_stock_item_or_404(db: Session, item_id: int) -> StockItem:
    item = db.get(StockItem, item_id)
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock item {item_id} not found",
        )
    return item


def create_stock_item(db: Session, payload: StockItemCreate) -> StockItem:
    now = datetime.now(timezone.utc)
    item = StockItem(
        name=payload.name,
        category=payload.category,
        image_url=payload.image_url,
        current_quantity=payload.current_quantity,
        par_level=payload.par_level,
        unit=payload.unit,
        last_updated=now,
    )
    db.add(item)
    db.flush()

    if payload.current_quantity > 0:
        db.add(
            StockLog(
                stock_item_id=item.id,
                change_amount=payload.current_quantity,
                reason="initial_stock",
                created_at=now,
            )
        )

    db.commit()
    db.refresh(item)
    return item


def set_stock_level(
    db: Session,
    item_id: int,
    new_quantity: float,
    reason: str = "daily_check",
) -> tuple[StockItem, StockLog | None]:
    if new_quantity < 0:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="current_quantity cannot be negative",
        )

    stmt = select(StockItem).where(StockItem.id == item_id).with_for_update()
    item = db.scalar(stmt)
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock item {item_id} not found",
        )

    delta = round(new_quantity - item.current_quantity, 6)
    now = datetime.now(timezone.utc)
    item.current_quantity = new_quantity
    item.last_updated = now

    log: StockLog | None = None
    if delta != 0:
        log = StockLog(
            stock_item_id=item.id,
            change_amount=delta,
            reason=reason,
            created_at=now,
        )
        db.add(log)

    db.commit()
    db.refresh(item)
    if log is not None:
        db.refresh(log)
    return item, log


def update_stock_item(
    db: Session,
    item_id: int,
    payload: StockItemUpdate,
) -> StockItem:
    stmt = select(StockItem).where(StockItem.id == item_id).with_for_update()
    item = db.scalar(stmt)
    if item is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Stock item {item_id} not found",
        )

    updates = payload.model_dump(exclude_unset=True)
    now = datetime.now(timezone.utc)

    if "current_quantity" in updates and updates["current_quantity"] is not None:
        new_qty = updates.pop("current_quantity")
        delta = round(new_qty - item.current_quantity, 6)
        item.current_quantity = new_qty
        if delta != 0:
            db.add(
                StockLog(
                    stock_item_id=item.id,
                    change_amount=delta,
                    reason="daily_check",
                    created_at=now,
                )
            )

    for field, value in updates.items():
        setattr(item, field, value)

    item.last_updated = now
    db.commit()
    db.refresh(item)
    return item


def delete_stock_item(db: Session, item_id: int) -> None:
    item = get_stock_item_or_404(db, item_id)
    db.delete(item)
    db.commit()