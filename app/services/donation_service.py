# services/donation_service.py
#
# HOW IT WORKS (explain to students):
#
#   Step 1 -> Controller receives raw JSON from HTTP request
#   Step 2 -> Controller calls DonationService and passes the raw data (dict)
#   Step 3 -> DonationService creates a Donation object and fills it using setters
#   Step 4 -> DonationService calls Database with the Donation object's values
#   Step 5 -> Database runs the SQL query
#   Step 6 -> Result comes back as a dict row from DB
#   Step 7 -> DonationService creates a Donation object from that row using setters
#   Step 8 -> DonationService returns ApiResponse.success(donation.to_dict())
#   Step 9 -> Controller sends it back as standard JSON response

from app.db.database import Database
from app.models.donation_model import Donation
from app.utils.api_response import ApiResponse


class DonationService:

    def __init__(self, db: Database):
        self.db = db
        print("[DonationService] Initialized")

    # -----------------------------------------------------------------------
    # Private helper: turn a DB row (dict) into a Donation object using setters
    # -----------------------------------------------------------------------
    def _row_to_donation(self, row):
        donate = Donation()

        donate.set_id(row["id"])
        donate.set_donor_type(row["donor_type"])
        donate.set_donor_name(row["donor_name"])
        donate.set_donation_date(row["donation_date"])
        donate.set_donation_category(row["donation_category"])
        donate.set_amount(row["amount"])
        donate.set_payment_method(row["payment_method"])
        donate.set_transaction_id(row["transaction_id"])
        donate.set_receipt_required(row["receipt_required"])
        donate.set_receipt_number(row["receipt_number"])
        donate.set_email_donor(row["email_donor"])
        donate.set_notes(row["notes"])
        donate.set_created_at(row["created_at"])
        donate.set_updated_at(row["updated_at"])
        donate.set_is_active(row["is_active"])

        print(f"[DonationService] Row mapped to object -> {donate}")
        return donate

    # -----------------------------------------------------------------------
    # Private helper: fetch donation by id, return None if not found
    # -----------------------------------------------------------------------
    def _find_by_did(self, did):
        row = self.db.one(
            """SELECT id, donor_type, donor_name, donation_date, donation_category,
                      amount, payment_method, transaction_id, receipt_required, receipt_number,
                      email_donor, notes, created_at, updated_at, is_active 
               FROM donations WHERE id = %s AND is_active = 1""",  # ← added AND is_active = 1
            (did,)
        )
        if not row:
            print(f"[DonationService] Donation id={did} NOT FOUND or inactive")
            return None
        return self._row_to_donation(row)
    # -----------------------------------------------------------------------
    # CREATE
    # -----------------------------------------------------------------------
    def create(self, data):
        print(f"[DonationService] create() called with data={data}")

        # # Check if email already exists
        # existing = self.db.one("SELECT id FROM donations WHERE email_donor = %s", (data.get("email_donor"),))
        # if existing:
        #     return ApiResponse.conflict("Donator email already exists")

        # Step 1: Create Donation object
        donate = Donation()

        # Step 2: Fill Donation object using setters
        donate.set_donor_type(data.get("donor_type"))
        donate.set_donor_name(data.get("donor_name"))
        donate.set_donation_category(data.get("donation_category"))
        donate.set_amount(data.get("amount"))
        donate.set_payment_method(data.get("payment_method"))
        donate.set_transaction_id(data.get("transaction_id"))
        donate.set_receipt_required(data.get("receipt_required"))
        donate.set_receipt_number(data.get("receipt_number"))
        donate.set_email_donor(data.get("email_donor"))
        donate.set_notes(data.get("notes"))

        print(f"[DonationService] Donation object ready -> {donate}")

        # Step 3: Pass Donation object values to Database
        new_id = self.db.run(
            """INSERT INTO donations (donor_type, donor_name, donation_category,amount, 
            payment_method, transaction_id, receipt_required, receipt_number, email_donor, notes)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
            (
                donate.get_donor_type(), donate.get_donor_name(), donate.get_donation_category(),
                donate.get_amount(), donate.get_payment_method(), donate.get_transaction_id(),
                donate.get_receipt_required(), donate.get_receipt_number(), donate.get_email_donor(),
                donate.get_notes()
            )
        )

        # Step 4: Fetch saved record and return as ApiResponse
        saved_donate = self._find_by_did(new_id)
        print(f"[DonationService] create() done -> {saved_donate}")
        return ApiResponse.created(data=saved_donate.to_dict(), message="Donation created successfully")

    # -----------------------------------------------------------------------
    # GET ALL
    # -----------------------------------------------------------------------
    def get_all(self):
        print("[DonationService] get_all() called")

        rows = self.db.all(
            """SELECT id, donor_type, donor_name, donation_date, donation_category,
                      amount, payment_method, transaction_id, receipt_required, receipt_number,
                      email_donor, notes, created_at, updated_at, is_active 
               FROM donations WHERE is_active = 1"""  # ← added WHERE is_active = 1
        )

        result = []
        for row in rows:
            donate = self._row_to_donation(row)
            result.append(donate.to_dict())

        print(f"[DonationService] get_all() returning {len(result)} donations")
        return ApiResponse.success(data=result, message=f"{len(result)} donations retrieved")

    # -----------------------------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------------------------
    def get_by_did(self, did):
        print(f"[DonationService] get_by_did({did}) called")

        donate = self._find_by_did(did)
        if not donate:
            return ApiResponse.not_found(f"Donation with id={did} not found")

        return ApiResponse.success(data=donate.to_dict(), message="Donation retrieved successfully")

    # -----------------------------------------------------------------------
    # GET BY DONATION CATEGORY
    # -----------------------------------------------------------------------
    def get_by_donation_category(self, catg):
        print(f"[DonationService] get_by_donation_category('{catg}') called")

        rows = self.db.all(
            """SELECT id, donor_type, donor_name, donation_date, donation_category,
                      amount, payment_method, transaction_id, receipt_required, receipt_number,
                      email_donor, notes, created_at, updated_at, is_active 
               FROM donations WHERE donation_category = %s AND is_active = 1""",  # ← added AND is_active = 1
            (catg,)
        )

        result = []
        for row in rows:
            donate = self._row_to_donation(row)
            result.append(donate.to_dict())

        print(f"[DonationService] get_by_donation_category() returning {len(result)} donations")
        return ApiResponse.success(data=result, message=f"{len(result)} donations in '{catg}'")

    # -----------------------------------------------------------------------
    # UPDATE
    # -----------------------------------------------------------------------
    def update(self, did, data):
        print(f"[DonationService] update({did}) called with data={data}")

        donate = self._find_by_did(did)
        if not donate:
            return ApiResponse.not_found(f"Donation with id={did} not found")

        print(f"[DonationService] Existing donation -> {donate}")

        # Apply only the fields that were sent using setters
        if data.get("donor_type")         is not None: donate.set_donor_type(data["donor_type"])
        if data.get("donor_name")         is not None: donate.set_donor_name(data["donor_name"])
        if data.get("donation_category")  is not None: donate.set_donation_category(data["donation_category"])
        if data.get("amount")             is not None: donate.set_amount(data["amount"])
        if data.get("payment_method")     is not None: donate.set_payment_method(data["payment_method"])
        if data.get("transaction_id")     is not None: donate.set_transaction_id(data["transaction_id"])
        if data.get("receipt_required")   is not None: donate.set_receipt_required(data["receipt_required"])
        if data.get("receipt_number")     is not None :donate.set_receipt_number(data["receipt_number"])
        if data.get("email_donor")        is not None: donate.set_email_donor(data["email_donor"])
        if data.get("notes")              is not None: donate.set_notes(data["notes"])
        if data.get("is_active")          is not None: donate.set_is_active(data["is_active"])

        print(f"[DonationService] Updated donation object -> {donate}")

        self.db.run(
            """UPDATE donations
               SET donor_type = %s, donor_name = %s, donation_category = %s, amount = %s,
                   payment_method = %s, transaction_id = %s, receipt_required = %s, receipt_number = %s,
                   email_donor = %s, notes = %s, is_active = %s
               WHERE id = %s""",
            (
                donate.get_donor_type(), donate.get_donor_name(),donate.get_donation_category(),
                donate.get_amount(), donate.get_payment_method(), donate.get_transaction_id(),
                donate.get_receipt_required(), donate.get_receipt_number(), donate.get_email_donor(),
                donate.get_notes(),donate.get_is_active(), did

            )
        )

        updated_donate = self._find_by_did(did)
        print(f"[DonationService] update() done -> {updated_donate}")
        return ApiResponse.success(data=updated_donate.to_dict(), message="Donation updated successfully")

    # -----------------------------------------------------------------------
    # DELETE
    # -----------------------------------------------------------------------
    def delete(self, did):
        print(f"[DonationService] delete({did}) called")

        donate = self._find_by_did(did)
        if not donate:
            return ApiResponse.not_found(f"Donation with id={did} not found")

        # Soft delete — just mark inactive
        self.db.run(
            "UPDATE donations SET is_active = 0 WHERE id = %s",  # ← was DELETE, now UPDATE
            (did,)
        )
        print(f"[DonationService] Soft deleted -> {donate}")
        return ApiResponse.success(message=f"Donation '{donate.full_donor_name()}' deleted successfully")

