# controllers/volunteer_controller.py

from fastapi import APIRouter, Depends, Body
from app.db.database import Database, get_db
from app.services.volunteer_service import VolunteerService
from app.utils.api_response import ApiResponse

router = APIRouter(prefix="/volunteers", tags=["Volunteers"])


def get_service(db: Database = Depends(get_db)):
    return VolunteerService(db)


@router.post("/")
def create_volunteer(data: dict = Body(...), service: VolunteerService = Depends(get_service)):
    print(f"[VolunteerController] POST /volunteers  body={data}")
    for field in ("first_name", "last_name", "email", "phone"):
        if not data.get(field):
            return ApiResponse.validation_error(f"'{field}' is required")
    return service.create(data)


@router.get("/")
def get_all_volunteers(service: VolunteerService = Depends(get_service)):
    print("[VolunteerController] GET /volunteers")
    return service.get_all()


@router.get("/{vid}")
def get_volunteer(vid: int, service: VolunteerService = Depends(get_service)):
    print(f"[VolunteerController] GET /volunteers/{vid}")
    return service.get_by_vid(vid)


@router.put("/{vid}")
def update_volunteer(vid: int, data: dict = Body(...), service: VolunteerService = Depends(get_service)):
    print(f"[VolunteerController] PUT /volunteers/{vid}  body={data}")
    return service.update(vid, data)


@router.delete("/{vid}")
def delete_volunteer(vid: int, service: VolunteerService = Depends(get_service)):
    print(f"[VolunteerController] DELETE /volunteers/{vid}")
    return service.delete(vid)