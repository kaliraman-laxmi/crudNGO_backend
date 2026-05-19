# controllers/donation_controller.py
# Controller is responsible for:
#   1. Receiving the HTTP request
#   2. Reading the JSON body  (FastAPI reads it automatically via Body(...))
#   3. Basic validation (required fields)
#   4. Calling the Service
#   5. Returning ApiResponse (standard format for every response)

from fastapi import APIRouter, Depends, Body
from app.db.database import Database, get_db
from app.services.donation_service import DonationService
from app.utils.api_response import ApiResponse

router = APIRouter(prefix="/donations", tags=["Donations"])


def get_service(db: Database = Depends(get_db)):
    return DonationService(db)


# ── POST /api/v1/donations  →  Create a new donation ─────────────────────────
@router.post("/")
def create_donation(data: dict = Body(...), service: DonationService = Depends(get_service)):
    print(f"[DonationController] POST /donations  body={data}")

    for field in ("donor_type", "donor_name", "email_donor"):
        if not data.get(field):
            return ApiResponse.validation_error(f"'{field}' is required")

    return service.create(data)


# ── GET /api/v1/donations  →  Get all donations ───────────────────────────────
@router.get("/")
def get_all_donations(service: DonationService = Depends(get_service)):
    print("[DonationController] GET /donations")
    return service.get_all()


# ── GET /api/v1/donations/donation_category/{catg}  →  Filter by donation_category ──────────
@router.get("/donation_category/{catg}")
def get_by_donation_category(catg: str, service: DonationService = Depends(get_service)):
    print(f"[DonationController] GET /donations/donation_category/{catg}")
    return service.get_by_donation_category(catg)


# ── GET /api/v1/donations/{did}  →  Get one donation ─────────────────────────
@router.get("/{did}")
def get_donation(did: int, service: DonationService = Depends(get_service)):
    print(f"[DonationController] GET /donations/{did}")
    return service.get_by_did(did)


# ── PUT /api/v1/donations/{did}  →  Update a donation ───────────────────────
@router.put("/{did}")
def update_donation(did: int, data: dict = Body(...), service: DonationService = Depends(get_service)):
    print(f"[DonationController] PUT /donations/{did}  body={data}")
    return service.update(did, data)


# ── DELETE /api/v1/donations/{did}  →  Delete a donation ────────────────────
@router.delete("/{did}")
def delete_donation(did: int, service: DonationService = Depends(get_service)):
    print(f"[DonationController] DELETE /donations/{did}")
    return service.delete(did)
