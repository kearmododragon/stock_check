from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.schemas.event import EventCreate, EventRead
from app.services.events import create_event, list_events

router = APIRouter(prefix="/events", tags=["events"])


@router.get("", response_model=list[EventRead])
def read_events(db: Session = Depends(get_db)) -> list[EventRead]:
    return list_events(db)


@router.post("", response_model=EventRead, status_code=status.HTTP_201_CREATED)
def add_event(
    payload: EventCreate,
    db: Session = Depends(get_db),
) -> EventRead:
    return create_event(db, payload)

@router.get("/{event_id}", response_model=EventRead)
def read_event(event_id: int, db: Session = Depends(get_db)) -> EventRead:
    return get_event_or_404(db, event_id)


@router.delete("/{event_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_event(event_id: int, db: Session = Depends(get_db)) -> None:
    delete_event(db, event_id)