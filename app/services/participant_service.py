from app.db.database import Database
from app.models.participant_model import Participant
from app.utils.api_response import ApiResponse


class ParticipantService:

    def __init__(self, db: Database):
        self.db = db
        print("[ParticipantService] Initialized")

    def _row_to_participant(self, row):
        p = Participant()
        p.set_participant_id(row["participant_id"])
        p.set_participant_name(row["participant_name"])
        p.set_participant_phone(row["participant_phone"])
        p.set_participant_email(row["participant_email"])
        p.set_participant_aadhaar(row["participant_aadhaar"])
        p.set_participant_address(row["participant_address"])
        p.set_participant_type(row["participant_type"])
        p.set_registration_date(row["registration_date"])
        p.set_is_active(row["is_active"])
        print(f"[ParticipantService] Row mapped -> {p}")
        return p

    def _find_by_pid(self, pid):
        row = self.db.one(
            """SELECT participant_id, participant_name, participant_phone,
                      participant_email, participant_aadhaar, participant_address,
                      participant_type, registration_date, is_active
               FROM participants
               WHERE participant_id = %s AND is_active = 1""",
            (pid,)
        )
        if not row:
            print(f"[ParticipantService] Participant id={pid} NOT FOUND or inactive")
            return None
        return self._row_to_participant(row)

    # -----------------------------------------------------------------------
    # CREATE
    # -----------------------------------------------------------------------
    def create(self, data):
        print("[ParticipantService] create() called")

        p = Participant()
        p.set_participant_name(data.get("participant_name"))
        p.set_participant_phone(data.get("participant_phone"))
        p.set_participant_email(data.get("participant_email"))
        p.set_participant_aadhaar(data.get("participant_aadhaar"))
        p.set_participant_address(data.get("participant_address"))
        p.set_participant_type(data.get("participant_type"))
        p.set_registration_date(data.get("registration_date"))

        new_id = self.db.run(
            """INSERT INTO participants
                   (participant_name, participant_phone, participant_email,
                    participant_aadhaar, participant_address, participant_type,
                    registration_date)
               VALUES (%s, %s, %s, %s, %s, %s, %s)""",
            (
                p.get_participant_name(),    p.get_participant_phone(),
                p.get_participant_email(),   p.get_participant_aadhaar(),
                p.get_participant_address(), p.get_participant_type(),
                p.get_registration_date(),
            )
        )
        saved = self._find_by_pid(new_id)
        return ApiResponse.created(data=saved.to_dict(), message="Participant created successfully")

    # -----------------------------------------------------------------------
    # GET ALL
    # -----------------------------------------------------------------------
    def get_all(self):
        print("[ParticipantService] get_all() called")
        rows = self.db.all(
            """SELECT participant_id, participant_name, participant_phone,
                      participant_email, participant_aadhaar, participant_address,
                      participant_type, registration_date, is_active
               FROM participants
               WHERE is_active = 1"""
        )
        result = [self._row_to_participant(row).to_dict() for row in rows]
        return ApiResponse.success(data=result, message=f"{len(result)} participants retrieved")

    # -----------------------------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------------------------
    def get_by_pid(self, pid):
        print(f"[ParticipantService] get_by_pid({pid}) called")
        p = self._find_by_pid(pid)
        if not p:
            return ApiResponse.not_found(f"Participant with id={pid} not found")
        return ApiResponse.success(data=p.to_dict(), message="Participant retrieved successfully")

    # -----------------------------------------------------------------------
    # UPDATE
    # -----------------------------------------------------------------------
    def update(self, pid, data):
        print(f"[ParticipantService] update({pid}) called")
        p = self._find_by_pid(pid)
        if not p:
            return ApiResponse.not_found(f"Participant with id={pid} not found")

        if data.get("participant_name")    is not None: p.set_participant_name(data["participant_name"])
        if data.get("participant_phone")   is not None: p.set_participant_phone(data["participant_phone"])
        if data.get("participant_email")   is not None: p.set_participant_email(data["participant_email"])
        if data.get("participant_aadhaar") is not None: p.set_participant_aadhaar(data["participant_aadhaar"])
        if data.get("participant_address") is not None: p.set_participant_address(data["participant_address"])
        if data.get("participant_type")    is not None: p.set_participant_type(data["participant_type"])
        if data.get("registration_date")   is not None: p.set_registration_date(data["registration_date"])
        if data.get("is_active")           is not None: p.set_is_active(data["is_active"])

        self.db.run(
            """UPDATE participants
               SET participant_name=%s, participant_phone=%s, participant_email=%s,
                   participant_aadhaar=%s, participant_address=%s,
                   participant_type=%s, registration_date=%s, is_active=%s
               WHERE participant_id=%s""",
            (
                p.get_participant_name(),    p.get_participant_phone(),
                p.get_participant_email(),   p.get_participant_aadhaar(),
                p.get_participant_address(), p.get_participant_type(),
                p.get_registration_date(),   p.get_is_active(),
                pid
            )
        )
        updated = self._find_by_pid(pid)
        return ApiResponse.success(data=updated.to_dict(), message="Participant updated successfully")

    # -----------------------------------------------------------------------
    # DELETE (soft delete)
    # -----------------------------------------------------------------------
    def delete(self, pid):
        print(f"[ParticipantService] delete({pid}) called")
        p = self._find_by_pid(pid)
        if not p:
            return ApiResponse.not_found(f"Participant with id={pid} not found")
        self.db.run(
            "UPDATE participants SET is_active = 0 WHERE participant_id = %s", (pid,)
        )
        return ApiResponse.success(
            message=f"Participant '{p.get_participant_name()}' deleted successfully"
        )