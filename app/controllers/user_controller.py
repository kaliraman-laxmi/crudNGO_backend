# controllers/user_controller.py
# Controller is responsible for:
#   1. Receiving the HTTP request
#   2. Reading the JSON body  (FastAPI reads it automatically via Body(...))
#   3. Basic validation (required fields)
#   4. Calling the Service
#   5. Returning ApiResponse (standard format for every response)

from fastapi import APIRouter, Depends, Body
from app.db.database import Database, get_db
from app.services.user_service import UserService
from app.utils.api_response import ApiResponse

router = APIRouter(prefix="/users", tags=["Users"])


def get_service(db: Database = Depends(get_db)):
    return UserService(db)


# ── POST /api/v1/users  →  Create a new user ─────────────────────────────────
@router.post("/")
def create_user(data: dict = Body(...), service: UserService = Depends(get_service)):
    print(f"[UserController] POST /users  body={data}")

    for field in ("username", "email", "password"):
        if not data.get(field):
            return ApiResponse.validation_error(f"'{field}' is required")

    return service.create(data)


# ── GET /api/v1/users  →  Get all users ──────────────────────────────────────
@router.get("/")
def get_all_users(service: UserService = Depends(get_service)):
    print("[UserController] GET /users")
    return service.get_all()


# ── GET /api/v1/users/{uid}  →  Get one user ─────────────────────────────────
@router.get("/{uid}")
def get_user(uid: int, service: UserService = Depends(get_service)):
    print(f"[UserController] GET /users/{uid}")
    return service.get_by_id(uid)


# ── PUT /api/v1/users/{uid}  →  Update a user ────────────────────────────────
@router.put("/{uid}")
def update_user(uid: int, data: dict = Body(...), service: UserService = Depends(get_service)):
    print(f"[UserController] PUT /users/{uid}  body={data}")
    return service.update(uid, data)


# ── DELETE /api/v1/users/{uid}  →  Delete a user ─────────────────────────────
@router.delete("/{uid}")
def delete_user(uid: int, service: UserService = Depends(get_service)):
    print(f"[UserController] DELETE /users/{uid}")
    return service.delete(uid)
