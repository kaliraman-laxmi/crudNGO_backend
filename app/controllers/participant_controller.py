# controllers/participant_controller.py
# Controller is responsible for:
#   1. Receiving the HTTP request
#   2. Reading the JSON body  (FastAPI reads it automatically via Body(...))
#   3. Basic validation (required fields)
#   4. Calling the Service
#   5. Returning ApiResponse (standard format for every response)

from fastapi import APIRouter, Depends, Body
from app.db.database import Database, get_db
from app.services.participant_service import ParticipantService
from app.utils.api_response import ApiResponse

router = APIRouter(prefix="/participants", tags=["Participant"])


def get_service(db: Database = Depends(get_db)):
    return ParticipantService(db)


# ── POST /api/v1/participants  →  Create a new participant ─────────────────────────
@router.post("/")
def create_participant(data: dict = Body(...), service: ParticipantService = Depends(get_service)):
    print(f"[ParticipantController] POST /participants body={data}")

    for field in ("participant_name", "participant_phone", "participant_email",
                  "participant_aadhaar", "participant_address", "participant_type"):
        if not data.get(field):
            return ApiResponse.validation_error(f"'{field}' is required")

    return service.create(data)


# ── GET /api/v1/participants  →  Get all participants ───────────────────────────────
@router.get("/")
def get_all_participants(service: ParticipantService = Depends(get_service)):
    print("[ParticipantController] GET /participants")
    return service.get_all()


# ── GET /api/v1/participants/participant_type/{typ}  →  Filter by participant_type ──────────
@router.get("/participant_type/{typ}")
def get_by_participant_type(typ: str, service: ParticipantService = Depends(get_service)):
    print(f"[ParticipantController] GET /participants/participant_type/{typ}")
    return service.get_by_participant_type(typ)


# ── GET /api/v1/participants/{pid}  →  Get one participant ─────────────────────────
@router.get("/{pid}")
def get_participant(pid: int, service: ParticipantService = Depends(get_service)):
    print(f"[ParticipantController] GET /participants/{pid}")
    return service.get_by_pid(pid)


# ── PUT /api/v1/participants/{pid}  →  Update a participant ───────────────────────
@router.put("/{pid}")
def update_participant(pid: int, data: dict = Body(...), service: ParticipantService = Depends(get_service)):
    print(f"[ParticipantController] PUT /participants/{pid}  body={data}")
    return service.update(pid, data)


# ── DELETE /api/v1/participants/{pid}  →  Delete a participant ────────────────────
@router.delete("/{pid}")
def delete_participant(pid: int, service: ParticipantService = Depends(get_service)):
    print(f"[ParticipantController] DELETE /participants/{pid}")
    return service.delete(pid)
