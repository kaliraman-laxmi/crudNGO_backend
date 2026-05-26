# services/member_service.py

from app.db.database import Database
from app.models.member_model import Member
from app.utils.api_response import ApiResponse


class MemberService:

    def __init__(self, db: Database):
        self.db = db
        print("[MemberService] Initialized")

    # -----------------------------------------------------------------------
    # Private helper: DB row → Member object
    # -----------------------------------------------------------------------
    def _row_to_member(self, row):
        m = Member()
        m.set_id(row["id"])
        m.set_first_name(row["first_name"])
        m.set_last_name(row["last_name"])
        m.set_gender(row["gender"])
        m.set_dob(row["dob"])
        m.set_mobile(row["mobile"])
        m.set_email(row["email"])
        m.set_address(row["address"])
        m.set_city(row["city"])
        m.set_state(row["state"])
        m.set_country(row["country"])
        m.set_aadhar(row["aadhar"])
        m.set_membership_type(row["membership_type"])
        m.set_start_date(row["start_date"])
        m.set_expiry_date(row["expiry_date"])
        m.set_photo(row["photo"])
        m.set_status(row["status"])
        m.set_notes(row["notes"])
        m.set_created_at(row["created_at"])
        m.set_updated_at(row["updated_at"])
        m.set_is_active(row["is_active"])
        print(f"[MemberService] Row mapped -> {m}")
        return m

    # -----------------------------------------------------------------------
    # Private helper: fetch by id, only active
    # -----------------------------------------------------------------------
    def _find_by_mid(self, mid):
        row = self.db.one(
            """SELECT id, first_name, last_name, gender, dob, mobile, email,
                      address, city, state, country, aadhar, membership_type,
                      start_date, expiry_date, photo, status, notes,
                      created_at, updated_at, is_active
               FROM members WHERE id = %s AND is_active = 1""",
            (mid,)
        )
        if not row:
            print(f"[MemberService] Member id={mid} NOT FOUND or inactive")
            return None
        return self._row_to_member(row)

    # -----------------------------------------------------------------------
    # CREATE
    # -----------------------------------------------------------------------
    def create(self, data):
        print(f"[MemberService] create() called with data={data}")

        m = Member()
        m.set_first_name(data.get("first_name"))
        m.set_last_name(data.get("last_name"))
        m.set_gender(data.get("gender"))
        m.set_dob(data.get("dob"))
        m.set_mobile(data.get("mobile"))
        m.set_email(data.get("email"))
        m.set_address(data.get("address"))
        m.set_city(data.get("city"))
        m.set_state(data.get("state"))
        m.set_country(data.get("country", "India"))
        m.set_aadhar(data.get("aadhar"))
        m.set_membership_type(data.get("membership_type"))
        m.set_start_date(data.get("start_date"))
        m.set_expiry_date(data.get("expiry_date"))
        m.set_photo(data.get("photo"))
        m.set_status(data.get("status", "Active"))
        m.set_notes(data.get("notes"))

        new_id = self.db.run(
            """INSERT INTO members (first_name, last_name, gender, dob, mobile, email,
               address, city, state, country, aadhar, membership_type, start_date,
               expiry_date, photo, status, notes)
               VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
            (
                m.get_first_name(), m.get_last_name(), m.get_gender(), m.get_dob(),
                m.get_mobile(), m.get_email(), m.get_address(), m.get_city(),
                m.get_state(), m.get_country(), m.get_aadhar(), m.get_membership_type(),
                m.get_start_date(), m.get_expiry_date(), m.get_photo(),
                m.get_status(), m.get_notes()
            )
        )

        saved = self._find_by_mid(new_id)
        return ApiResponse.created(data=saved.to_dict(), message="Member created successfully")

    # -----------------------------------------------------------------------
    # GET ALL
    # -----------------------------------------------------------------------
    def get_all(self):
        print("[MemberService] get_all() called")
        rows = self.db.all(
            """SELECT id, first_name, last_name, gender, dob, mobile, email,
                      address, city, state, country, aadhar, membership_type,
                      start_date, expiry_date, photo, status, notes,
                      created_at, updated_at, is_active
               FROM members WHERE is_active = 1"""
        )
        result = [self._row_to_member(row).to_dict() for row in rows]
        return ApiResponse.success(data=result, message=f"{len(result)} members retrieved")

    # -----------------------------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------------------------
    def get_by_mid(self, mid):
        print(f"[MemberService] get_by_mid({mid}) called")
        m = self._find_by_mid(mid)
        if not m:
            return ApiResponse.not_found(f"Member with id={mid} not found")
        return ApiResponse.success(data=m.to_dict(), message="Member retrieved successfully")

    # -----------------------------------------------------------------------
    # UPDATE
    # -----------------------------------------------------------------------
    def update(self, mid, data):
        print(f"[MemberService] update({mid}) called")
        m = self._find_by_mid(mid)
        if not m:
            return ApiResponse.not_found(f"Member with id={mid} not found")

        if data.get("first_name")      is not None: m.set_first_name(data["first_name"])
        if data.get("last_name")       is not None: m.set_last_name(data["last_name"])
        if data.get("gender")          is not None: m.set_gender(data["gender"])
        if data.get("dob")             is not None: m.set_dob(data["dob"])
        if data.get("mobile")          is not None: m.set_mobile(data["mobile"])
        if data.get("email")           is not None: m.set_email(data["email"])
        if data.get("address")         is not None: m.set_address(data["address"])
        if data.get("city")            is not None: m.set_city(data["city"])
        if data.get("state")           is not None: m.set_state(data["state"])
        if data.get("country")         is not None: m.set_country(data["country"])
        if data.get("aadhar")          is not None: m.set_aadhar(data["aadhar"])
        if data.get("membership_type") is not None: m.set_membership_type(data["membership_type"])
        if data.get("start_date")      is not None: m.set_start_date(data["start_date"])
        if data.get("expiry_date")     is not None: m.set_expiry_date(data["expiry_date"])
        if data.get("photo")           is not None: m.set_photo(data["photo"])
        if data.get("status")          is not None: m.set_status(data["status"])
        if data.get("notes")           is not None: m.set_notes(data["notes"])
        if data.get("is_active")       is not None: m.set_is_active(data["is_active"])

        self.db.run(
            """UPDATE members
               SET first_name=%s, last_name=%s, gender=%s, dob=%s, mobile=%s, email=%s,
                   address=%s, city=%s, state=%s, country=%s, aadhar=%s, membership_type=%s,
                   start_date=%s, expiry_date=%s, photo=%s, status=%s, notes=%s, is_active=%s
               WHERE id=%s""",
            (
                m.get_first_name(), m.get_last_name(), m.get_gender(), m.get_dob(),
                m.get_mobile(), m.get_email(), m.get_address(), m.get_city(),
                m.get_state(), m.get_country(), m.get_aadhar(), m.get_membership_type(),
                m.get_start_date(), m.get_expiry_date(), m.get_photo(),
                m.get_status(), m.get_notes(), m.get_is_active(), mid
            )
        )

        updated = self._find_by_mid(mid)
        return ApiResponse.success(data=updated.to_dict(), message="Member updated successfully")

    # -----------------------------------------------------------------------
    # DELETE (soft delete)
    # -----------------------------------------------------------------------
    def delete(self, mid):
        print(f"[MemberService] delete({mid}) called")
        m = self._find_by_mid(mid)
        if not m:
            return ApiResponse.not_found(f"Member with id={mid} not found")

        self.db.run("UPDATE members SET is_active = 0 WHERE id = %s", (mid,))
        return ApiResponse.success(message=f"Member '{m.full_name()}' deleted successfully")