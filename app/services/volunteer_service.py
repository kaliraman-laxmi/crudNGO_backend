# services/volunteer_service.py

from app.db.database import Database
from app.models.volunteer_model import Volunteer
from app.utils.api_response import ApiResponse


class VolunteerService:

    def __init__(self, db: Database):
        self.db = db
        print("[VolunteerService] Initialized")

    def _row_to_volunteer(self, row):
        v = Volunteer()
        v.set_id(row["id"])
        v.set_first_name(row["first_name"])
        v.set_last_name(row["last_name"])
        v.set_gender(row["gender"])
        v.set_dob(row["dob"])
        v.set_phone(row["phone"])
        v.set_email(row["email"])
        v.set_address(row["address"])
        v.set_skills(row["skills"])
        v.set_availability_days(row["availability_days"])
        v.set_timing(row["timing"])
        v.set_id_proof(row["id_proof"])
        v.set_status(row["status"])
        v.set_notes(row["notes"])
        v.set_created_at(row["created_at"])
        v.set_updated_at(row["updated_at"])
        v.set_is_active(row["is_active"])
        print(f"[VolunteerService] Row mapped -> {v}")
        return v

    def _find_by_vid(self, vid):
        row = self.db.one(
            """SELECT id, first_name, last_name, gender, dob, phone, email, address,
                      skills, availability_days, timing, id_proof, status, notes,
                      created_at, updated_at, is_active
               FROM volunteers WHERE id = %s AND is_active = 1""",
            (vid,)
        )
        if not row:
            print(f"[VolunteerService] Volunteer id={vid} NOT FOUND or inactive")
            return None
        return self._row_to_volunteer(row)

    # -----------------------------------------------------------------------
    # CREATE
    # -----------------------------------------------------------------------
    def create(self, data):
        print(f"[VolunteerService] create() called")
        v = Volunteer()
        v.set_first_name(data.get("first_name"))
        v.set_last_name(data.get("last_name"))
        v.set_gender(data.get("gender"))
        v.set_dob(data.get("dob"))
        v.set_phone(data.get("phone"))
        v.set_email(data.get("email"))
        v.set_address(data.get("address"))
        v.set_skills(data.get("skills"))
        v.set_availability_days(data.get("availability_days"))
        v.set_timing(data.get("timing"))
        v.set_id_proof(data.get("id_proof"))
        v.set_status(data.get("status", "Active"))
        v.set_notes(data.get("notes"))

        new_id = self.db.run(
            """INSERT INTO volunteers (first_name, last_name, gender, dob, phone, email,
               address, skills, availability_days, timing, id_proof, status, notes)
               VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
            (
                v.get_first_name(), v.get_last_name(), v.get_gender(), v.get_dob(),
                v.get_phone(), v.get_email(), v.get_address(), v.get_skills(),
                v.get_availability_days(), v.get_timing(), v.get_id_proof(),
                v.get_status(), v.get_notes()
            )
        )
        saved = self._find_by_vid(new_id)
        return ApiResponse.created(data=saved.to_dict(), message="Volunteer created successfully")

    # -----------------------------------------------------------------------
    # GET ALL
    # -----------------------------------------------------------------------
    def get_all(self):
        print("[VolunteerService] get_all() called")
        rows = self.db.all(
            """SELECT id, first_name, last_name, gender, dob, phone, email, address,
                      skills, availability_days, timing, id_proof, status, notes,
                      created_at, updated_at, is_active
               FROM volunteers WHERE is_active = 1"""
        )
        result = [self._row_to_volunteer(row).to_dict() for row in rows]
        return ApiResponse.success(data=result, message=f"{len(result)} volunteers retrieved")

    # -----------------------------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------------------------
    def get_by_vid(self, vid):
        print(f"[VolunteerService] get_by_vid({vid}) called")
        v = self._find_by_vid(vid)
        if not v:
            return ApiResponse.not_found(f"Volunteer with id={vid} not found")
        return ApiResponse.success(data=v.to_dict(), message="Volunteer retrieved successfully")

    # -----------------------------------------------------------------------
    # UPDATE
    # -----------------------------------------------------------------------
    def update(self, vid, data):
        print(f"[VolunteerService] update({vid}) called")
        v = self._find_by_vid(vid)
        if not v:
            return ApiResponse.not_found(f"Volunteer with id={vid} not found")

        if data.get("first_name")        is not None: v.set_first_name(data["first_name"])
        if data.get("last_name")         is not None: v.set_last_name(data["last_name"])
        if data.get("gender")            is not None: v.set_gender(data["gender"])
        if data.get("dob")               is not None: v.set_dob(data["dob"])
        if data.get("phone")             is not None: v.set_phone(data["phone"])
        if data.get("email")             is not None: v.set_email(data["email"])
        if data.get("address")           is not None: v.set_address(data["address"])
        if data.get("skills")            is not None: v.set_skills(data["skills"])
        if data.get("availability_days") is not None: v.set_availability_days(data["availability_days"])
        if data.get("timing")            is not None: v.set_timing(data["timing"])
        if data.get("id_proof")          is not None: v.set_id_proof(data["id_proof"])
        if data.get("status")            is not None: v.set_status(data["status"])
        if data.get("notes")             is not None: v.set_notes(data["notes"])
        if data.get("is_active")         is not None: v.set_is_active(data["is_active"])

        self.db.run(
            """UPDATE volunteers
               SET first_name=%s, last_name=%s, gender=%s, dob=%s, phone=%s, email=%s,
                   address=%s, skills=%s, availability_days=%s, timing=%s, id_proof=%s,
                   status=%s, notes=%s, is_active=%s
               WHERE id=%s""",
            (
                v.get_first_name(), v.get_last_name(), v.get_gender(), v.get_dob(),
                v.get_phone(), v.get_email(), v.get_address(), v.get_skills(),
                v.get_availability_days(), v.get_timing(), v.get_id_proof(),
                v.get_status(), v.get_notes(), v.get_is_active(), vid
            )
        )
        updated = self._find_by_vid(vid)
        return ApiResponse.success(data=updated.to_dict(), message="Volunteer updated successfully")

    # -----------------------------------------------------------------------
    # DELETE (soft delete)
    # -----------------------------------------------------------------------
    def delete(self, vid):
        print(f"[VolunteerService] delete({vid}) called")
        v = self._find_by_vid(vid)
        if not v:
            return ApiResponse.not_found(f"Volunteer with id={vid} not found")
        self.db.run("UPDATE volunteers SET is_active = 0 WHERE id = %s", (vid,))
        return ApiResponse.success(message=f"Volunteer '{v.full_name()}' deleted successfully")