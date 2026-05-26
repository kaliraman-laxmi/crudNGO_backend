from app.db.database import Database
from app.models.receipt_model import Receipt
from app.utils.api_response import ApiResponse


class ReceiptService:

    def __init__(self, db: Database):
        self.db = db
        print("[ReceiptService] Initialized")

    # -----------------------------------------------------------------------
    # Private helpers
    # -----------------------------------------------------------------------
    def _row_to_receipt(self, row):
        r = Receipt()
        r.set_id(row["id"])
        r.set_receipt_number(row["receipt_number"])
        r.set_donation_id(row["donation_id"])
        r.set_donor_name(row["donor_name"])
        r.set_amount(row["amount"])
        r.set_issue_date(row["issue_date"])
        r.set_generated_by(row["generated_by"])
        r.set_created_at(row["created_at"])
        r.set_updated_at(row["updated_at"])
        r.set_is_active(row["is_active"])
        print(f"[ReceiptService] Row mapped -> {r}")
        return r

    def _find_by_rid(self, rid):
        row = self.db.one(
            """SELECT id, receipt_number, donation_id, donor_name, amount,
                      issue_date, generated_by, created_at, updated_at, is_active
               FROM receipts WHERE id = %s AND is_active = 1""",
            (rid,)
        )
        if not row:
            print(f"[ReceiptService] Receipt id={rid} NOT FOUND or inactive")
            return None
        return self._row_to_receipt(row)

    def _generate_receipt_number(self):
        """Auto-generate next receipt number e.g. RCPT-1001, RCPT-1002 ..."""
        row = self.db.one("SELECT COUNT(*) AS total FROM receipts")
        count = row["total"] if row else 0
        return f"RCPT-{1001 + count}"

    def _fetch_donation(self, donation_id):
        """Fetch donor_name and amount from donations table."""
        return self.db.one(
            "SELECT donor_name, amount FROM donations WHERE id = %s AND is_active = 1",
            (donation_id,)
        )

    # -----------------------------------------------------------------------
    # FETCH DONATION INFO  (called by frontend on Donation ID input)
    # -----------------------------------------------------------------------
    def get_donation_info(self, donation_id):
        print(f"[ReceiptService] get_donation_info({donation_id}) called")
        donation = self._fetch_donation(donation_id)
        if not donation:
            return ApiResponse.not_found(f"Donation with id={donation_id} not found")
        return ApiResponse.success(
            data={
                "donor_name": donation["donor_name"],
                "amount":     float(donation["amount"]),
            },
            message="Donation info fetched"
        )

    # -----------------------------------------------------------------------
    # CREATE
    # -----------------------------------------------------------------------
    def create(self, data):
        print(f"[ReceiptService] create() called with data={data}")

        donation_id = data.get("donation_id")

        # Check the donation actually exists
        donation = self._fetch_donation(donation_id)
        if not donation:
            return ApiResponse.not_found(f"Donation with id={donation_id} not found")

        # Prevent duplicate receipt for the same donation
        existing = self.db.one(
            "SELECT id FROM receipts WHERE donation_id = %s AND is_active = 1",
            (donation_id,)
        )
        if existing:
            return ApiResponse.conflict("A receipt already exists for this donation")

        r = Receipt()
        r.set_receipt_number(self._generate_receipt_number())
        r.set_donation_id(donation_id)
        r.set_donor_name(donation["donor_name"])       # auto-fetched from donations
        r.set_amount(donation["amount"])               # auto-fetched from donations
        r.set_issue_date(data.get("issue_date"))
        r.set_generated_by(data.get("generated_by", "Admin"))

        new_id = self.db.run(
            """INSERT INTO receipts
                   (receipt_number, donation_id, donor_name, amount, issue_date, generated_by)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (
                r.get_receipt_number(), r.get_donation_id(),
                r.get_donor_name(),     r.get_amount(),
                r.get_issue_date(),     r.get_generated_by(),
            )
        )
        saved = self._find_by_rid(new_id)
        return ApiResponse.created(data=saved.to_dict(), message="Receipt generated successfully")

    # -----------------------------------------------------------------------
    # GET ALL
    # -----------------------------------------------------------------------
    def get_all(self):
        print("[ReceiptService] get_all() called")
        rows = self.db.all(
            """SELECT id, receipt_number, donation_id, donor_name, amount,
                      issue_date, generated_by, created_at, updated_at, is_active
               FROM receipts WHERE is_active = 1
               ORDER BY id DESC"""
        )
        result = [self._row_to_receipt(row).to_dict() for row in rows]
        return ApiResponse.success(data=result, message=f"{len(result)} receipts retrieved")

    # -----------------------------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------------------------
    def get_by_rid(self, rid):
        print(f"[ReceiptService] get_by_rid({rid}) called")
        r = self._find_by_rid(rid)
        if not r:
            return ApiResponse.not_found(f"Receipt with id={rid} not found")
        return ApiResponse.success(data=r.to_dict(), message="Receipt retrieved successfully")

    # -----------------------------------------------------------------------
    # UPDATE  (only issue_date is editable; receipt_number & amounts are locked)
    # -----------------------------------------------------------------------
    def update(self, rid, data):
        print(f"[ReceiptService] update({rid}) called with data={data}")
        r = self._find_by_rid(rid)
        if not r:
            return ApiResponse.not_found(f"Receipt with id={rid} not found")

        if data.get("issue_date") is not None:
            r.set_issue_date(data["issue_date"])
        if data.get("is_active") is not None:
            r.set_is_active(data["is_active"])

        self.db.run(
            "UPDATE receipts SET issue_date = %s, is_active = %s WHERE id = %s",
            (r.get_issue_date(), r.get_is_active(), rid)
        )
        updated = self._find_by_rid(rid)
        return ApiResponse.success(data=updated.to_dict(), message="Receipt updated successfully")

    # -----------------------------------------------------------------------
    # DELETE (soft delete)
    # -----------------------------------------------------------------------
    def delete(self, rid):
        print(f"[ReceiptService] delete({rid}) called")
        r = self._find_by_rid(rid)
        if not r:
            return ApiResponse.not_found(f"Receipt with id={rid} not found")
        self.db.run("UPDATE receipts SET is_active = 0 WHERE id = %s", (rid,))
        return ApiResponse.success(
            message=f"Receipt '{r.get_receipt_number()}' deleted successfully"
        )