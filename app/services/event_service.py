# services/event_service.py
#
# HOW IT WORKS (explain to students):
#
#   Step 1 -> Controller receives raw JSON from HTTP request
#   Step 2 -> Controller calls EventService and passes the raw data (dict)
#   Step 3 -> EventService creates an Event object and fills it using setters
#   Step 4 -> EventService calls Database with the Event object's values
#   Step 5 -> Database runs the SQL query
#   Step 6 -> Result comes back as a dict row from DB
#   Step 7 -> EventService creates an Event object from that row using setters
#   Step 8 -> EventService returns ApiResponse.success(event.to_dict())
#   Step 9 -> Controller sends it back as standard JSON response

from app.db.database import Database
from app.models.event_model import Event
from app.utils.api_response import ApiResponse


class EventService:

    def __init__(self, db: Database):
        self.db = db
        print("[EventService] Initialized")

    # -----------------------------------------------------------------------
    # Private helper: turn a DB row (dict) into an Event object using setters
    # -----------------------------------------------------------------------
    def _row_to_event(self, row):
        evnt = Event()

        evnt.set_event_id(row["event_id"])
        evnt.set_participant_id(row["participant_id"])
        evnt.set_event_name(row["event_name"])
        evnt.set_event_type(row["event_type"])
        evnt.set_description(row["description"])
        evnt.set_start_date(row["start_date"])
        evnt.set_end_date(row["end_date"])
        evnt.set_venue(row["venue"])
        evnt.set_city(row["city"])
        evnt.set_requirements(row["requirements"])
        evnt.set_expected_participants(row["expected_participants"])
        evnt.set_event_budget(row["event_budget"])
        evnt.set_coordinator(row["coordinator"])
        evnt.set_volunteers_needed(row["volunteers_needed"])
        evnt.set_attachments(row["attachments"])
        evnt.set_created_at(row["created_at"])

        print(f"[EventService] Row mapped to object -> {evnt}")
        return evnt

    # -----------------------------------------------------------------------
    # Private helper: fetch event by id, return None if not found
    # -----------------------------------------------------------------------
    def _find_by_evid(self, evid):
        row = self.db.one(
            """SELECT event_id, participant_id, event_name, event_type, description,
                      start_date, end_date, venue, city, requirements, expected_participants,
                      event_budget, coordinator, volunteers_needed, attachments, created_at 
               FROM events WHERE event_id = %s""",
            (evid,)
        )
        if not row:
            print(f"[EventService] Event id={evid} NOT FOUND")
            return None
        return self._row_to_event(row)

    # -----------------------------------------------------------------------
    # CREATE
    # -----------------------------------------------------------------------
    def create(self, data):
        print(f"[EventService] create() called with data={data}")

        # Step 1: Create Event object
        evnt = Event()

        # Step 2: Fill Event object using setters
        evnt.set_participant_id(data.get("participant_id"))
        evnt.set_event_name(data.get("event_name"))
        evnt.set_event_type(data.get("event_type"))
        evnt.set_description(data.get("description"))
        evnt.set_start_date(data.get("start_date"))
        evnt.set_end_date(data.get("end_date"))
        evnt.set_venue(data.get("venue"))
        evnt.set_city(data.get("city"))
        evnt.set_requirements(data.get("requirements"))
        evnt.set_expected_participants(data.get("expected_participants"))
        evnt.set_event_budget(data.get("event_budget"))
        evnt.set_coordinator(data.get("coordinator"))
        evnt.set_volunteers_needed(data.get("volunteers_needed"))
        evnt.set_attachments(data.get("attachments"))

        print(f"[EventService] Event object ready -> {evnt}")

        # Step 3: Pass Event object values to Database
        new_id = self.db.run(
            """INSERT INTO events (participant_id, event_name, event_type, description, 
            start_date, end_date, venue, city, requirements, expected_participants, event_budget, 
            coordinator, volunteers_needed, attachments)
               VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)""",
            (
                evnt.get_participant_id(), evnt.get_event_name(), evnt.get_event_type(),
                evnt.get_description(), evnt.get_start_date(), evnt.get_end_date(),
                evnt.get_venue(), evnt.get_city(), evnt.get_requirements(),
                evnt.get_expected_participants(), evnt.get_event_budget(), evnt.get_coordinator(),
                evnt.get_volunteers_needed(), evnt.get_attachments()
            )
        )

        # Step 4: Fetch saved record and return as ApiResponse
        saved_event = self._find_by_evid(new_id)
        print(f"[EventService] create() done -> {saved_event}")
        return ApiResponse.created(data=saved_event.to_dict(), message="Event created successfully")

    # -----------------------------------------------------------------------
    # GET ALL
    # -----------------------------------------------------------------------
    def get_all(self):
        print("[EventService] get_all() called")

        rows = self.db.all(
            """SELECT event_id, participant_id, event_name, event_type, description,
                      start_date, end_date, venue, city, requirements, expected_participants, 
                      event_budget, coordinator, volunteers_needed , attachments, created_at 
               FROM events"""
        )

        result = []
        for row in rows:
            evnt = self._row_to_event(row)
            result.append(evnt.to_dict())

        print(f"[EventService] get_all() returning {len(result)} events")
        return ApiResponse.success(data=result, message=f"{len(result)} events retrieved")

    # -----------------------------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------------------------
    def get_by_evid(self, evid):
        print(f"[EventService] get_by_evid({evid}) called")

        evnt = self._find_by_evid(evid)
        if not evnt:
            return ApiResponse.not_found(f"Event with id={evid} not found")

        return ApiResponse.success(data=evnt.to_dict(), message="Event retrieved successfully")

    # -----------------------------------------------------------------------
    # GET BY CITY
    # -----------------------------------------------------------------------
    def get_by_city(self, cty):
        print(f"[EventService] get_by_city('{cty}') called")

        rows = self.db.all(
            """SELECT event_id, participant_id, event_name, event_type, description,
                      start_date, end_date, venue, city, requirements, expected_participants, 
                      event_budget, coordinator, volunteers_needed , attachments, created_at 
               FROM events WHERE city = %s""",
            (cty,)
        )

        result = []
        for row in rows:
            evnt = self._row_to_event(row)
            result.append(evnt.to_dict())

        print(f"[EventService] get_by_city() returning {len(result)} events")
        return ApiResponse.success(data=result, message=f"{len(result)} events in '{cty}'")

    # -----------------------------------------------------------------------
    # UPDATE
    # -----------------------------------------------------------------------
    def update(self, evid, data):
        print(f"[EventService] update({evid}) called with data={data}")

        evnt = self._find_by_evid(evid)
        if not evnt:
            return ApiResponse.not_found(f"Event with id={evid} not found")

        print(f"[EventService] Existing event -> {evnt}")

        # Apply only the fields that were sent using setters
        if data.get("participant_id")         is not None: evnt.set_participant_id(data["participant_id"])
        if data.get("event_name")             is not None: evnt.set_event_name(data["event_name"])
        if data.get("event_type")             is not None: evnt.set_event_type(data["event_type"])
        if data.get("description")            is not None: evnt.set_description(data["description"])
        if data.get("start_date")             is not None: evnt.set_start_date(data["start_date"])
        if data.get("end_date")               is not None: evnt.set_end_date(data["end_date"])
        if data.get("venue")                  is not None: evnt.set_venue(data["venue"])
        if data.get("city")                   is not None: evnt.set_city(data["city"])
        if data.get("requirements")           is not None: evnt.set_requirements(data["requirements"])
        if data.get("expected_participants")  is not None: evnt.set_expected_participants(data["expected_participants"])
        if data.get("event_budget")           is not None: evnt.set_event_budget(data["event_budget"])
        if data.get("coordinator")            is not None: evnt.set_coordinator(data["coordinator"])
        if data.get("volunteers_needed")      is not None: evnt.set_volunteers_needed(data["volunteers_needed"])
        if data.get("attachments")            is not None: evnt.set_attachments(data["attachments"])

        print(f"[EventService] Updated event object -> {evnt}")

        self.db.run(
            """UPDATE events
               SET participant_id = %s, event_name = %s, event_type = %s, description = %s,
                   start_date = %s, end_date = %s, venue = %s, city = %s,
                   requirements = %s, expected_participants = %s, event_budget = %s, 
                   coordinator = %s, volunteers_needed = %s, attachments = %s
               WHERE event_id = %s""",
            (
                evnt.get_participant_id(), evnt.get_event_name(), evnt.get_event_type(),
                evnt.get_description(), evnt.get_start_date(), evnt.get_end_date(), evnt.get_venue(),
                evnt.get_city(), evnt.get_requirements(), evnt.get_expected_participants(),
                evnt.get_event_budget(), evnt.get_coordinator(), evnt.get_volunteers_needed(),
                evnt.get_attachments(), evid

            )
        )

        updated_event = self._find_by_evid(evid)
        print(f"[EventService] update() done -> {updated_event}")
        return ApiResponse.success(data=updated_event.to_dict(), message="Event updated successfully")

    # -----------------------------------------------------------------------
    # DELETE
    # -----------------------------------------------------------------------
    def delete(self, evid):
        print(f"[EventService] delete({evid}) called")

        evnt = self._find_by_evid(evid)
        if not evnt:
            return ApiResponse.not_found(f"Event with id={evid} not found")

        self.db.run("DELETE FROM events WHERE event_id = %s", (evid,))
        print(f"[EventService] Deleted -> {evnt}")
        return ApiResponse.success(message=f"Event '{evnt.full_event_name()}' deleted successfully")
