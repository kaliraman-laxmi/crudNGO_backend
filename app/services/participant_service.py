# services/participant_service.py
#
# HOW IT WORKS (explain to students):
#
#   Step 1 -> Controller receives raw JSON from HTTP request
#   Step 2 -> Controller calls ParticipantService and passes the raw data (dict)
#   Step 3 -> ParticipantService creates a Participant object and fills it using setters
#   Step 4 -> ParticipantService calls Database with the Participant object's values
#   Step 5 -> Database runs the SQL query
#   Step 6 -> Result comes back as a dict row from DB
#   Step 7 -> ParticipantService creates a Participant object from that row using setters
#   Step 8 -> ParticipantService returns ApiResponse.success(participant.to_dict())
#   Step 9 -> Controller sends it back as standard JSON response

from app.db.database import Database
from app.models.participant_model import Participant
from app.utils.api_response import ApiResponse


class ParticipantService:

    def __init__(self, db: Database):
        self.db = db
        print("[ParticipantService] Initialized")

    # -----------------------------------------------------------------------
    # Private helper: turn a DB row (dict) into a Participant object using setters
    # -----------------------------------------------------------------------
    def _row_to_participant(self, row):
        partcip = Participant()

        partcip.set_participant_id(row["participant_id"])
        partcip.set_participant_name(row["participant_name"])
        partcip.set_participant_phone(row["participant_phone"])
        partcip.set_participant_email(row["participant_email"])
        partcip.set_participant_aadhaar(row["participant_aadhaar"])
        partcip.set_participant_address(row["participant_address"])
        partcip.set_participant_type(row["participant_type"])
        partcip.set_registration_date(row["registration_date"])
        partcip.set_is_active(row["is_active"])

        print(f"[ParticipantService] Row mapped to object -> {partcip}")
        return partcip

    # -----------------------------------------------------------------------
    # Private helper: fetch participant by id, return None if not found
    # -----------------------------------------------------------------------
    def _find_by_pid(self, pid):
        row = self.db.one(
            """SELECT participant_id, participant_name, participant_phone, participant_email, 
                      participant_aadhaar, participant_address, participant_type, registration_date, 
                      is_active 
               FROM participants WHERE participant_id = %s""",
            (pid,)
        )
        if not row:
            print(f"[ParticipantService] Participant id={pid} NOT FOUND")
            return None
        return self._row_to_participant(row)

    # -----------------------------------------------------------------------
    # CREATE
    # -----------------------------------------------------------------------
    def create(self, data):
        print(f"[ParticipantService] create() called with data={data}")

        # # Check if email already exists
        # existing = self.db.one("SELECT id FROM participants WHERE participant_email = %s", (data.get("participant_email"),))
        # if existing:
        #     return ApiResponse.conflict("Participant email already exists")

        # Step 1: Create Participant object
        partcip = Participant()

        # Step 2: Fill Donation object using setters
        partcip.set_participant_name(data.get("participant_name"))
        partcip.set_participant_phone(data.get("participant_phone"))
        partcip.set_participant_email(data.get("participant_email"))
        partcip.set_participant_aadhaar(data.get("participant_aadhaar"))
        partcip.set_participant_address(data.get("participant_address"))
        partcip.set_participant_type(data.get("participant_type"))

        print(f"[ParticipantService] Participant object ready -> {partcip}")

        # Step 3: Pass Participant object values to Database
        new_id = self.db.run(
            """INSERT INTO participants (participant_name, participant_phone, participant_email,  
            participant_aadhaar, participant_address, participant_type)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (
                partcip.get_participant_name(), partcip.get_participant_phone(),
                partcip.get_participant_email(), partcip.get_participant_aadhaar(),
                partcip.get_participant_address(), partcip.get_participant_type()
            )
        )

        # Step 4: Fetch saved record and return as ApiResponse
        saved_partcip = self._find_by_pid(new_id)
        print(f"[ParticipantService] create() done -> {saved_partcip}")
        return ApiResponse.created(data=saved_partcip.to_dict(), message="Participant created successfully")

    # -----------------------------------------------------------------------
    # GET ALL
    # -----------------------------------------------------------------------
    def get_all(self):
        print("[ParticipantService] get_all() called")

        rows = self.db.all(
            """SELECT participant_id, participant_name, participant_phone, participant_email, 
                      participant_aadhaar, participant_address, participant_type, registration_date, 
                      is_active 
               FROM participants WHERE is_active = TRUE"""
        )

        result = []
        for row in rows:
            partcip = self._row_to_participant(row)
            result.append(partcip.to_dict())

        print(f"[ParticipantService] get_all() returning {len(result)} participants")
        return ApiResponse.success(data=result, message=f"{len(result)} participants retrieved")

    # -----------------------------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------------------------
    def get_by_pid(self, pid):
        print(f"[ParticipantService] get_by_pid({pid}) called")

        partcip = self._find_by_pid(pid)
        if not partcip:
            return ApiResponse.not_found(f"Participant with id={pid} not found")

        return ApiResponse.success(data=partcip.to_dict(), message="Participant retrieved successfully")

    # -----------------------------------------------------------------------
    # GET BY DONATION CATEGORY
    # -----------------------------------------------------------------------
    def get_by_participant_type(self, typ):
        print(f"[ParticipantService] get_by_participant_type('{typ}') called")

        rows = self.db.all(
            """SELECT participant_id, participant_name, participant_phone, participant_email, 
                      participant_aadhaar, participant_address, participant_type, registration_date, is_active
                     
               FROM participants WHERE is_active = TRUE AND participant_type = %s""",
            (typ,)
        )

        result = []
        for row in rows:
            partcip = self._row_to_participant(row)
            result.append(partcip.to_dict())

        print(f"[ParticipantService] get_by_participant_type() returning {len(result)} participants")
        return ApiResponse.success(data=result, message=f"{len(result)} participants in '{typ}'")

    # -----------------------------------------------------------------------
    # UPDATE
    # -----------------------------------------------------------------------
    def update(self, pid, data):
        print(f"[ParticipantService] update({pid}) called with data={data}")

        partcip= self._find_by_pid(pid)
        if not partcip:
            return ApiResponse.not_found(f"Participant with id={pid} not found")

        print(f"[ParticipantService] Existing participant -> {partcip}")

        # Apply only the fields that were sent using setters
        if data.get("participant_name")     is not None: partcip.set_participant_name(data["participant_name"])
        if data.get("participant_phone")    is not None: partcip.set_participant_phone(data["participant_phone"])
        if data.get("participant_email")    is not None: partcip.set_participant_email(data["participant_email"])
        if data.get("participant_aadhaar")  is not None: partcip.set_participant_aadhaar(data["participant_aadhaar"])
        if data.get("participant_address")  is not None: partcip.set_participant_address(data["participant_address"])
        if data.get("participant_type")     is not None: partcip.set_participant_type(data["participant_type"])
        if data.get("is_active")            is not None :partcip.set_is_active(data["is_active"])

        print(f"[Participant Service] Updated participant object -> {partcip}")

        self.db.run(
            """UPDATE participants
               SET participant_name = %s, participant_phone = %s, participant_email = %s, 
                   participant_aadhaar = %s, participant_address = %s, participant_type = %s, is_active = %s
               WHERE participant_id = %s""",
            (
                partcip.get_participant_name(), partcip.get_participant_phone(),partcip.get_participant_email(),
                partcip.get_participant_aadhaar(), partcip.get_participant_address(),
                partcip.get_participant_type (), partcip.get_is_active(), pid
            )
        )

        updated_partcip = self._find_by_pid(pid)
        print(f"[ParticipantService] update() done -> {updated_partcip}")
        return ApiResponse.success(data=updated_partcip.to_dict(), message="Participant updated successfully")

    # -----------------------------------------------------------------------
    # DELETE
    # -----------------------------------------------------------------------
    def delete(self, pid):
        print(f"[ParticipantService] delete({pid}) called")

        partcip = self._find_by_pid(pid)
        if not partcip:
            return ApiResponse.not_found(f"Participant with id={pid} not found")

        # self.db.run("DELETE FROM participants WHERE participant_id  = %s", (pid,))
        self.db.run("UPDATE participants SET is_active = FALSE WHERE participant_id = %s", (pid,))
        print(f"[ParticipantService] Deleted -> {partcip}")
        return ApiResponse.success(message=f"Participant '{partcip.full_participant_name()}' deleted successfully")
