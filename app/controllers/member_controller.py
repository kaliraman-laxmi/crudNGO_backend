# controllers/member_controller.py

from fastapi import APIRouter, Depends, Body
from app.db.database import Database, get_db
from app.services.member_service import MemberService
from app.utils.api_response import ApiResponse

router = APIRouter(prefix="/members", tags=["Members"])


def get_service(db: Database = Depends(get_db)):
    return MemberService(db)


# ── POST /api/v1/members ──────────────────────────────────────────────────────
@router.post("/")
def create_member(data: dict = Body(...), service: MemberService = Depends(get_service)):
    print(f"[MemberController] POST /members  body={data}")
    for field in ("first_name", "last_name", "email", "mobile"):
        if not data.get(field):
            return ApiResponse.validation_error(f"'{field}' is required")
    return service.create(data)


# ── GET /api/v1/members ───────────────────────────────────────────────────────
@router.get("/")
def get_all_members(service: MemberService = Depends(get_service)):
    print("[MemberController] GET /members")
    return service.get_all()


# ── GET /api/v1/members/{mid} ─────────────────────────────────────────────────
@router.get("/{mid}")
def get_member(mid: int, service: MemberService = Depends(get_service)):
    print(f"[MemberController] GET /members/{mid}")
    return service.get_by_mid(mid)


# ── PUT /api/v1/members/{mid} ─────────────────────────────────────────────────
@router.put("/{mid}")
def update_member(mid: int, data: dict = Body(...), service: MemberService = Depends(get_service)):
    print(f"[MemberController] PUT /members/{mid}  body={data}")
    return service.update(mid, data)


# ── DELETE /api/v1/members/{mid} ──────────────────────────────────────────────
@router.delete("/{mid}")
def delete_member(mid: int, service: MemberService = Depends(get_service)):
    print(f"[MemberController] DELETE /members/{mid}")
    return service.delete(mid)