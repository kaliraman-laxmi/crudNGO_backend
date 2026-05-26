# models/event_model.py

class Event:

    def __init__(self):
        self._id                    = None
        self._event_name            = None
        self._event_type            = None
        self._description           = None
        self._start_date            = None
        self._end_date              = None
        self._venue                 = None
        self._city                  = None
        self._state                 = None
        self._country               = "India"
        self._requirements          = None
        self._expected_participants = None
        self._event_budget          = None
        self._coordinator           = None
        self._volunteers_needed     = None
        self._attachments           = None
        self._created_at            = None
        self._updated_at            = None
        self._is_active             = True

    def get_id(self):                       return self._id
    def set_id(self, v):                    self._id = v

    def get_event_name(self):               return self._event_name
    def set_event_name(self, v):            self._event_name = v

    def get_event_type(self):               return self._event_type
    def set_event_type(self, v):            self._event_type = v

    def get_description(self):              return self._description
    def set_description(self, v):           self._description = v

    def get_start_date(self):               return self._start_date
    def set_start_date(self, v):            self._start_date = v

    def get_end_date(self):                 return self._end_date
    def set_end_date(self, v):              self._end_date = v

    def get_venue(self):                    return self._venue
    def set_venue(self, v):                 self._venue = v

    def get_city(self):                     return self._city
    def set_city(self, v):                  self._city = v

    def get_state(self):                    return self._state
    def set_state(self, v):                 self._state = v

    def get_country(self):                  return self._country
    def set_country(self, v):               self._country = v

    def get_requirements(self):             return self._requirements
    def set_requirements(self, v):          self._requirements = v

    def get_expected_participants(self):    return self._expected_participants
    def set_expected_participants(self, v): self._expected_participants = v

    def get_event_budget(self):             return self._event_budget
    def set_event_budget(self, v):          self._event_budget = v

    def get_coordinator(self):              return self._coordinator
    def set_coordinator(self, v):           self._coordinator = v

    def get_volunteers_needed(self):        return self._volunteers_needed
    def set_volunteers_needed(self, v):     self._volunteers_needed = v

    def get_attachments(self):              return self._attachments
    def set_attachments(self, v):           self._attachments = v

    def get_created_at(self):               return self._created_at
    def set_created_at(self, v):            self._created_at = v

    def get_updated_at(self):               return self._updated_at
    def set_updated_at(self, v):            self._updated_at = v

    def get_is_active(self):                return self._is_active
    def set_is_active(self, v):             self._is_active = v

    def to_dict(self):
        return {
            "id":                    self._id,
            "event_name":            self._event_name,
            "event_type":            self._event_type,
            "description":           self._description,
            "start_date":            self._start_date.isoformat() if self._start_date else None,
            "end_date":              self._end_date.isoformat() if self._end_date else None,
            "venue":                 self._venue,
            "city":                  self._city,
            "state":                 self._state,
            "country":               self._country,
            "requirements":          self._requirements,
            "expected_participants": self._expected_participants,
            "event_budget":          self._event_budget,
            "coordinator":           self._coordinator,
            "volunteers_needed":     self._volunteers_needed,
            "attachments":           self._attachments,
            "created_at":            self._created_at.isoformat() if self._created_at else None,
            "updated_at":            self._updated_at.isoformat() if self._updated_at else None,
            "is_active":             self._is_active
        }

    def __repr__(self):
        return f"Event(id={self._id}, name={self._event_name})"