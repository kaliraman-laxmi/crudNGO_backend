from fastapi import APIRouter, Depends, Body
from app.db.database import Database, get_db
from app.services.participant_service import ParticipantService
from app.utils.api_response import ApiResponse

router = APIRouter(prefix="/participants", tags=["Participants"])


def get_service(db: Database = Depends(get_db)):
    return ParticipantService(db)


@router.post("/")
def create_participant(data: dict = Body(...), service: ParticipantService = Depends(get_service)):
    print(f"[ParticipantController] POST /participants  body={data}")
    for field in ("participant_name", "participant_phone", "participant_email",
                  "participant_address", "participant_type", "registration_date"):
        if not data.get(field):
            return ApiResponse.validation_error(f"'{field}' is required")
    return service.create(data)


@router.get("/")
def get_all_participants(service: ParticipantService = Depends(get_service)):
    print("[ParticipantController] GET /participants")
    return service.get_all()


@router.get("/{pid}")
def get_participant(pid: int, service: ParticipantService = Depends(get_service)):
    print(f"[ParticipantController] GET /participants/{pid}")
    return service.get_by_pid(pid)


@router.put("/{pid}")
def update_participant(pid: int, data: dict = Body(...), service: ParticipantService = Depends(get_service)):
    print(f"[ParticipantController] PUT /participants/{pid}  body={data}")
    return service.update(pid, data)


@router.delete("/{pid}")
def delete_participant(pid: int, service: ParticipantService = Depends(get_service)):
    print(f"[ParticipantController] DELETE /participants/{pid}")
    return service.delete(pid)