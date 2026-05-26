# controllers/user_controller.py

from fastapi import APIRouter, Depends, Body
from app.db.database import Database, get_db
from app.services.user_service import UserService
from app.utils.api_response import ApiResponse

router = APIRouter(prefix="/users", tags=["Users"])


def get_service(db: Database = Depends(get_db)):
    return UserService(db)


@router.post("/")
def create_user(data: dict = Body(...), service: UserService = Depends(get_service)):
    print(f"[UserController] POST /users  body={data}")
    for field in ("username", "password", "full_name", "email", "role"):
        if not data.get(field):
            return ApiResponse.validation_error(f"'{field}' is required")
    return service.create(data)


@router.get("/")
def get_all_users(service: UserService = Depends(get_service)):
    print("[UserController] GET /users")
    return service.get_all()


@router.get("/{uid}")
def get_user(uid: int, service: UserService = Depends(get_service)):
    print(f"[UserController] GET /users/{uid}")
    return service.get_by_uid(uid)


@router.put("/{uid}")
def update_user(uid: int, data: dict = Body(...), service: UserService = Depends(get_service)):
    print(f"[UserController] PUT /users/{uid}  body={data}")
    return service.update(uid, data)


@router.delete("/{uid}")
def delete_user(uid: int, service: UserService = Depends(get_service)):
    print(f"[UserController] DELETE /users/{uid}")
    return service.delete(uid)