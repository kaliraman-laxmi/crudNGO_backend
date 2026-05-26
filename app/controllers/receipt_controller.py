from fastapi import APIRouter, Depends, Body
from app.db.database import Database, get_db
from app.services.receipt_service import ReceiptService
from app.utils.api_response import ApiResponse

router = APIRouter(prefix="/receipts", tags=["Receipts"])


def get_service(db: Database = Depends(get_db)):
    return ReceiptService(db)


@router.get("/donation-info/{donation_id}")
def get_donation_info(donation_id: int, service: ReceiptService = Depends(get_service)):
    """Called by frontend when user types a Donation ID — returns donor_name + amount."""
    print(f"[ReceiptController] GET /receipts/donation-info/{donation_id}")
    return service.get_donation_info(donation_id)


@router.post("/")
def create_receipt(data: dict = Body(...), service: ReceiptService = Depends(get_service)):
    print(f"[ReceiptController] POST /receipts  body={data}")
    for field in ("donation_id", "issue_date"):
        if not data.get(field):
            return ApiResponse.validation_error(f"'{field}' is required")
    return service.create(data)


@router.get("/")
def get_all_receipts(service: ReceiptService = Depends(get_service)):
    print("[ReceiptController] GET /receipts")
    return service.get_all()


@router.get("/{rid}")
def get_receipt(rid: int, service: ReceiptService = Depends(get_service)):
    print(f"[ReceiptController] GET /receipts/{rid}")
    return service.get_by_rid(rid)


@router.put("/{rid}")
def update_receipt(rid: int, data: dict = Body(...), service: ReceiptService = Depends(get_service)):
    print(f"[ReceiptController] PUT /receipts/{rid}  body={data}")
    if not data.get("issue_date"):
        return ApiResponse.validation_error("'issue_date' is required")
    return service.update(rid, data)


@router.delete("/{rid}")
def delete_receipt(rid: int, service: ReceiptService = Depends(get_service)):
    print(f"[ReceiptController] DELETE /receipts/{rid}")
    return service.delete(rid)