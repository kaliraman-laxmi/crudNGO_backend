# services/event_service.py

from app.db.database import Database
from app.models.event_model import Event
from app.utils.api_response import ApiResponse


class EventService:

    def __init__(self, db: Database):
        self.db = db
        print("[EventService] Initialized")

    def _row_to_event(self, row):
        e = Event()
        e.set_id(row["id"])
        e.set_event_name(row["event_name"])
        e.set_event_type(row["event_type"])
        e.set_description(row["description"])
        e.set_start_date(row["start_date"])
        e.set_end_date(row["end_date"])
        e.set_venue(row["venue"])
        e.set_city(row["city"])
        e.set_state(row["state"])
        e.set_country(row["country"])
        e.set_requirements(row["requirements"])
        e.set_expected_participants(row["expected_participants"])
        e.set_event_budget(row["event_budget"])
        e.set_coordinator(row["coordinator"])
        e.set_volunteers_needed(row["volunteers_needed"])
        e.set_attachments(row["attachments"])
        e.set_created_at(row["created_at"])
        e.set_updated_at(row["updated_at"])
        e.set_is_active(row["is_active"])
        print(f"[EventService] Row mapped -> {e}")
        return e

    def _find_by_eid(self, eid):
        row = self.db.one(
            """SELECT id, event_name, event_type, description, start_date, end_date,
                      venue, city, state, country, requirements, expected_participants,
                      event_budget, coordinator, volunteers_needed, attachments,
                      created_at, updated_at, is_active
               FROM events WHERE id = %s AND is_active = 1""",
            (eid,)
        )
        if not row:
            print(f"[EventService] Event id={eid} NOT FOUND or inactive")
            return None
        return self._row_to_event(row)

    # -----------------------------------------------------------------------
    # CREATE
    # -----------------------------------------------------------------------
    def create(self, data):
        print(f"[EventService] create() called")
        e = Event()
        e.set_event_name(data.get("event_name"))
        e.set_event_type(data.get("event_type"))
        e.set_description(data.get("description"))
        e.set_start_date(data.get("start_date"))
        e.set_end_date(data.get("end_date"))
        e.set_venue(data.get("venue"))
        e.set_city(data.get("city"))
        e.set_state(data.get("state"))
        e.set_country(data.get("country", "India"))
        e.set_requirements(data.get("requirements"))
        e.set_expected_participants(data.get("expected_participants"))
        e.set_event_budget(data.get("event_budget"))
        e.set_coordinator(data.get("coordinator"))
        e.set_volunteers_needed(data.get("volunteers_needed"))
        e.set_attachments(data.get("attachments"))

        new_id = self.db.run(
            """INSERT INTO events (event_name, event_type, description, start_date, end_date,
               venue, city, state, country, requirements, expected_participants,
               event_budget, coordinator, volunteers_needed, attachments)
               VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)""",
            (
                e.get_event_name(), e.get_event_type(), e.get_description(),
                e.get_start_date(), e.get_end_date(), e.get_venue(),
                e.get_city(), e.get_state(), e.get_country(),
                e.get_requirements(), e.get_expected_participants(),
                e.get_event_budget(), e.get_coordinator(),
                e.get_volunteers_needed(), e.get_attachments()
            )
        )
        saved = self._find_by_eid(new_id)
        return ApiResponse.created(data=saved.to_dict(), message="Event created successfully")

    # -----------------------------------------------------------------------
    # GET ALL
    # -----------------------------------------------------------------------
    def get_all(self):
        print("[EventService] get_all() called")
        rows = self.db.all(
            """SELECT id, event_name, event_type, description, start_date, end_date,
                      venue, city, state, country, requirements, expected_participants,
                      event_budget, coordinator, volunteers_needed, attachments,
                      created_at, updated_at, is_active
               FROM events WHERE is_active = 1 ORDER BY start_date DESC"""
        )
        result = [self._row_to_event(row).to_dict() for row in rows]
        return ApiResponse.success(data=result, message=f"{len(result)} events retrieved")

    # -----------------------------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------------------------
    def get_by_eid(self, eid):
        print(f"[EventService] get_by_eid({eid}) called")
        e = self._find_by_eid(eid)
        if not e:
            return ApiResponse.not_found(f"Event with id={eid} not found")
        return ApiResponse.success(data=e.to_dict(), message="Event retrieved successfully")

    # -----------------------------------------------------------------------
    # UPDATE
    # -----------------------------------------------------------------------
    def update(self, eid, data):
        print(f"[EventService] update({eid}) called")
        e = self._find_by_eid(eid)
        if not e:
            return ApiResponse.not_found(f"Event with id={eid} not found")

        if data.get("event_name")            is not None: e.set_event_name(data["event_name"])
        if data.get("event_type")            is not None: e.set_event_type(data["event_type"])
        if data.get("description")           is not None: e.set_description(data["description"])
        if data.get("start_date")            is not None: e.set_start_date(data["start_date"])
        if data.get("end_date")              is not None: e.set_end_date(data["end_date"])
        if data.get("venue")                 is not None: e.set_venue(data["venue"])
        if data.get("city")                  is not None: e.set_city(data["city"])
        if data.get("state")                 is not None: e.set_state(data["state"])
        if data.get("country")               is not None: e.set_country(data["country"])
        if data.get("requirements")          is not None: e.set_requirements(data["requirements"])
        if data.get("expected_participants") is not None: e.set_expected_participants(data["expected_participants"])
        if data.get("event_budget")          is not None: e.set_event_budget(data["event_budget"])
        if data.get("coordinator")           is not None: e.set_coordinator(data["coordinator"])
        if data.get("volunteers_needed")     is not None: e.set_volunteers_needed(data["volunteers_needed"])
        if data.get("attachments")           is not None: e.set_attachments(data["attachments"])
        if data.get("is_active")             is not None: e.set_is_active(data["is_active"])

        self.db.run(
            """UPDATE events
               SET event_name=%s, event_type=%s, description=%s, start_date=%s, end_date=%s,
                   venue=%s, city=%s, state=%s, country=%s, requirements=%s,
                   expected_participants=%s, event_budget=%s, coordinator=%s,
                   volunteers_needed=%s, attachments=%s, is_active=%s
               WHERE id=%s""",
            (
                e.get_event_name(), e.get_event_type(), e.get_description(),
                e.get_start_date(), e.get_end_date(), e.get_venue(),
                e.get_city(), e.get_state(), e.get_country(),
                e.get_requirements(), e.get_expected_participants(),
                e.get_event_budget(), e.get_coordinator(),
                e.get_volunteers_needed(), e.get_attachments(),
                e.get_is_active(), eid
            )
        )
        updated = self._find_by_eid(eid)
        return ApiResponse.success(data=updated.to_dict(), message="Event updated successfully")

    # -----------------------------------------------------------------------
    # DELETE (soft delete)
    # -----------------------------------------------------------------------
    def delete(self, eid):
        print(f"[EventService] delete({eid}) called")
        e = self._find_by_eid(eid)
        if not e:
            return ApiResponse.not_found(f"Event with id={eid} not found")
        self.db.run("UPDATE events SET is_active = 0 WHERE id = %s", (eid,))
        return ApiResponse.success(message=f"Event '{e.get_event_name()}' deleted successfully")