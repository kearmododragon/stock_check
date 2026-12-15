from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.stock import (
    StockItemCreate,
    StockItemRead,
    StockItemUpdate,
    StockLevelUpdate,
)
from app.services.stock import (
    create_stock_item,
    delete_stock_item,
    get_stock_item_or_404,
    list_stock_items,
    set_stock_level,
    update_stock_item,
)

router = APIRouter(prefix="/stock", tags=["stock"])


@router.get("", response_model=list[StockItemRead])
def read_stock_items(db: Session = Depends(get_db)) -> list[StockItemRead]:
    return list_stock_items(db)


@router.get("/{item_id}", response_model=StockItemRead)
def read_stock_item(item_id: int, db: Session = Depends(get_db)) -> StockItemRead:
    return get_stock_item_or_404(db, item_id)


@router.post("", response_model=StockItemRead, status_code=status.HTTP_201_CREATED)
def add_stock_item(
    payload: StockItemCreate,
    db: Session = Depends(get_db),
) -> StockItemRead:
    return create_stock_item(db, payload)


@router.patch("/{item_id}/level", response_model=StockItemRead)
def update_stock_level(
    item_id: int,
    payload: StockLevelUpdate,
    db: Session = Depends(get_db),
) -> StockItemRead:
    item, _ = set_stock_level(
        db=db,
        item_id=item_id,
        new_quantity=payload.current_quantity,
        reason=payload.reason,
    )
    return item


@router.patch("/{item_id}", response_model=StockItemRead)
def patch_stock_item(
    item_id: int,
    payload: StockItemUpdate,
    db: Session = Depends(get_db),
) -> StockItemRead:
    return update_stock_item(db, item_id, payload)


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_stock_item(item_id: int, db: Session = Depends(get_db)) -> None:
    delete_stock_item(db, item_id)