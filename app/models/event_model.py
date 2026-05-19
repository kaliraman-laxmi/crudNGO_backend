# models/event_model.py
# This is our Event class - like a blueprint for an Event object
# We store data in private variables (_variable) and access them using getter/setter

class Event:

    def __init__(self):
        # Private variables - we don't access these directly from outside
        self._event_id                  = None
        self._participant_id            = None
        self._event_name                = None
        self._event_type                = None
        self._description               = None
        self._start_date                = None
        self._end_date                  = None
        self._venue                     = None
        self._city                      = None
        self._requirements              = None
        self._expected_participants     = None
        self._event_budget              = None
        self._coordinator               = None
        self._volunteers_needed         = None
        self._attachments               = None
        self._created_at                = None

    # ---------- event_id ----------

    def get_event_id (self):
        return self._event_id

    def set_event_id(self, event_id):
        self._event_id = event_id

    # ---------- participant_id ----------

    def get_participant_id(self):
        return self._participant_id

    def set_participant_id(self, participant_id):
        self._participant_id = participant_id

    # ---------- event_name ----------

    def get_event_name(self):
        return self._event_name

    def set_event_name(self, event_name):
        self._event_name = event_name

    # ---------- event_type ----------

    def get_event_type(self):
        return self._event_type

    def set_event_type(self, event_type):
        self._event_type = event_type

    # ---------- description ----------

    def get_description(self):
        return self._description

    def set_description(self, description):
        self._description = description

    # ---------- start_date ----------

    def get_start_date(self):
        return self._start_date

    def set_start_date(self, start_date):
        self._start_date = start_date

    # ---------- end_date ----------

    def get_end_date(self):
        return self._end_date

    def set_end_date(self, end_date):
        self._end_date = end_date

    # ---------- venue ----------

    def get_venue(self):
        return self._venue

    def set_venue(self, venue):
        self._venue = venue

    # ---------- city ----------

    def get_city(self):
        return self._city

    def set_city(self, city):
        self._city = city

    # ---------- requirements ----------

    def get_requirements(self):
        return self._requirements

    def set_requirements(self, requirements):
        self._requirements = requirements

    # ---------- expected_participants ----------

    def get_expected_participants(self):
        return self._expected_participants

    def set_expected_participants(self, expected_participants):
        self._expected_participants = expected_participants

    # ---------- event_budget ----------

    def get_event_budget(self):
        return self._event_budget

    def set_event_budget(self, event_budget):
        self._event_budget = event_budget

    # ---------- coordinator ----------

    def get_coordinator(self):
        return self._coordinator

    def set_coordinator(self, coordinator):
        self._coordinator = coordinator

    # ---------- volunteers_needed ----------

    def get_volunteers_needed(self):
        return self._volunteers_needed

    def set_volunteers_needed(self, volunteers_needed):
        self._volunteers_needed = volunteers_needed

    # ---------- attachments ----------

    def get_attachments(self):
        return self._attachments

    def set_attachments(self, attachments):
        self._attachments = attachments


    # ---------- created_at ----------

    def get_created_at(self):
        return self._created_at

    def set_created_at(self, created_at):
        self._created_at = created_at


    # ---------- event_id and event_name helper ----------

    def full_event_name(self):
        return f"{self._event_type} {self._event_name}"

    # ---------- to_dict ----------
    # Converts Event object to a dictionary so we can send it as JSON response

    def to_dict(self):
        return {
            "event_id"              : self._event_id,
            "participant_id"        : int(self._participant_id) if self._participant_id is not None else None,
            "event_name"            : self._event_name,
            "event_type"            : self._event_type,
            "description"           : self._description,
            "start_date"            : self._start_date.isoformat() if self._start_date else None,
            "end_date"              : self._end_date.isoformat() if self._end_date else None,
            "venue"                 : self._venue,
            "city"                  : self._city,
            "requirements"          : self._requirements,
            "expected_participants" : int(self._expected_participants) if self._expected_participants is not None else None,
            "event_budget"          : int(self._event_budget) if self._event_budget is not None else None,
            "coordinator"           : self._coordinator,
            "volunteers_needed"     : int(self._volunteers_needed) if self._volunteers_needed is not None else None,
            "attachments"           : self._attachments,
            "created_at"            : self._created_at.isoformat() if self._created_at else None,
        }

    def __repr__(self):
        return f"Event(id={self._event_id}, name={self.full_event_name()}, city={self._city})"
