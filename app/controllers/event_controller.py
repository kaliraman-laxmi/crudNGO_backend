# controllers/event_controller.py

from fastapi import APIRouter, Depends, Body
from app.db.database import Database, get_db
from app.services.event_service import EventService
from app.utils.api_response import ApiResponse

router = APIRouter(prefix="/events", tags=["Events"])


def get_service(db: Database = Depends(get_db)):
    return EventService(db)


@router.post("/")
def create_event(data: dict = Body(...), service: EventService = Depends(get_service)):
    print(f"[EventController] POST /events  body={data}")
    for field in ("event_name", "event_type", "start_date", "end_date", "coordinator"):
        if not data.get(field):
            return ApiResponse.validation_error(f"'{field}' is required")
    return service.create(data)


@router.get("/")
def get_all_events(service: EventService = Depends(get_service)):
    print("[EventController] GET /events")
    return service.get_all()


@router.get("/{eid}")
def get_event(eid: int, service: EventService = Depends(get_service)):
    print(f"[EventController] GET /events/{eid}")
    return service.get_by_eid(eid)


@router.put("/{eid}")
def update_event(eid: int, data: dict = Body(...), service: EventService = Depends(get_service)):
    print(f"[EventController] PUT /events/{eid}  body={data}")
    return service.update(eid, data)


@router.delete("/{eid}")
def delete_event(eid: int, service: EventService = Depends(get_service)):
    print(f"[EventController] DELETE /events/{eid}")
    return service.delete(eid)