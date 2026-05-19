# controllers/event_controller.py
# Controller is responsible for:
#   1. Receiving the HTTP request
#   2. Reading the JSON body  (FastAPI reads it automatically via Body(...))
#   3. Basic validation (required fields)
#   4. Calling the Service
#   5. Returning ApiResponse (standard format for every response)

from fastapi import APIRouter, Depends, Body
from app.db.database import Database, get_db
from app.services.event_service import EventService
from app.utils.api_response import ApiResponse

router = APIRouter(prefix="/events", tags=["Events"])


def get_service(db: Database = Depends(get_db)):
    return EventService(db)


# ── POST /api/v1/events  →  Create a new event ─────────────────────────
@router.post("/")
def create_event(data: dict = Body(...), service: EventService = Depends(get_service)):
    print(f"[EventController] POST /events  body={data}")

    for field in ("participant_id", "event_name", "event_type", "description",
                  "start_date", "end_date", "venue", "city", "requirements", "expected_participants",
                  "event_budget", "coordinator", "volunteers_needed", "attachments"):
        if not data.get(field):
            return ApiResponse.validation_error(f"'{field}' is required")

    return service.create(data)


# ── GET /api/v1/events  →  Get all events ───────────────────────────────
@router.get("/")
def get_all_events(service: EventService = Depends(get_service)):
    print("[EventController] GET /events")
    return service.get_all()


# ── GET /api/v1/events/city/{cty}  →  Filter by city ──────────
@router.get("/city/{cty}")
def get_by_city(cty: str, service: EventService = Depends(get_service)):
    print(f"[EventController] GET /events/city/{cty}")
    return service.get_by_city(cty)


# ── GET /api/v1/events/{evid}  →  Get one event ─────────────────────────
@router.get("/{evid}")
def get_event(evid: int, service: EventService = Depends(get_service)):
    print(f"[EventController] GET /events/{evid}")
    return service.get_by_evid(evid)


# ── PUT /api/v1/events/{evid}  →  Update an event ───────────────────────
@router.put("/{evid}")
def update_event(evid: int, data: dict = Body(...), service: EventService = Depends(get_service)):
    print(f"[EventController] PUT /events/{evid}  body={data}")
    return service.update(evid, data)


# ── DELETE /api/v1/events/{evid}  →  Delete a event ────────────────────
@router.delete("/{evid}")
def delete_event(evid: int, service: EventService = Depends(get_service)):
    print(f"[EventController] DELETE /events/{evid}")
    return service.delete(evid)
