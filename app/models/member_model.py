# models/member_model.py
# Blueprint for a Member object — private variables with getters/setters

class Member:

    def __init__(self):
        self._id              = None
        self._first_name      = None
        self._last_name       = None
        self._gender          = None
        self._dob             = None
        self._mobile          = None
        self._email           = None
        self._address         = None
        self._city            = None
        self._state           = None
        self._country         = "India"
        self._aadhar          = None
        self._membership_type = None
        self._start_date      = None
        self._expiry_date     = None
        self._photo           = None
        self._status          = "Active"
        self._notes           = None
        self._created_at      = None
        self._updated_at      = None
        self._is_active       = True

    def get_id(self):              return self._id
    def set_id(self, v):           self._id = v

    def get_first_name(self):      return self._first_name
    def set_first_name(self, v):   self._first_name = v

    def get_last_name(self):       return self._last_name
    def set_last_name(self, v):    self._last_name = v

    def get_gender(self):          return self._gender
    def set_gender(self, v):       self._gender = v

    def get_dob(self):             return self._dob
    def set_dob(self, v):          self._dob = v

    def get_mobile(self):          return self._mobile
    def set_mobile(self, v):       self._mobile = v

    def get_email(self):           return self._email
    def set_email(self, v):        self._email = v

    def get_address(self):         return self._address
    def set_address(self, v):      self._address = v

    def get_city(self):            return self._city
    def set_city(self, v):         self._city = v

    def get_state(self):           return self._state
    def set_state(self, v):        self._state = v

    def get_country(self):         return self._country
    def set_country(self, v):      self._country = v

    def get_aadhar(self):          return self._aadhar
    def set_aadhar(self, v):       self._aadhar = v

    def get_membership_type(self): return self._membership_type
    def set_membership_type(self, v): self._membership_type = v

    def get_start_date(self):      return self._start_date
    def set_start_date(self, v):   self._start_date = v

    def get_expiry_date(self):     return self._expiry_date
    def set_expiry_date(self, v):  self._expiry_date = v

    def get_photo(self):           return self._photo
    def set_photo(self, v):        self._photo = v

    def get_status(self):          return self._status
    def set_status(self, v):       self._status = v

    def get_notes(self):           return self._notes
    def set_notes(self, v):        self._notes = v

    def get_created_at(self):      return self._created_at
    def set_created_at(self, v):   self._created_at = v

    def get_updated_at(self):      return self._updated_at
    def set_updated_at(self, v):   self._updated_at = v

    def get_is_active(self):       return self._is_active
    def set_is_active(self, v):    self._is_active = v

    def full_name(self):
        return f"{self._first_name} {self._last_name}"

    def to_dict(self):
        return {
            "id":              self._id,
            "first_name":      self._first_name,
            "last_name":       self._last_name,
            "gender":          self._gender,
            "dob":             self._dob.isoformat() if self._dob else None,
            "mobile":          self._mobile,
            "email":           self._email,
            "address":         self._address,
            "city":            self._city,
            "state":           self._state,
            "country":         self._country,
            "aadhar":          self._aadhar,
            "membership_type": self._membership_type,
            "start_date":      self._start_date.isoformat() if self._start_date else None,
            "expiry_date":     self._expiry_date.isoformat() if self._expiry_date else None,
            "photo":           self._photo,
            "status":          self._status,
            "notes":           self._notes,
            "created_at":      self._created_at.isoformat() if self._created_at else None,
            "updated_at":      self._updated_at.isoformat() if self._updated_at else None,
            "is_active":       self._is_active
        }

    def __repr__(self):
        return f"Member(id={self._id}, name={self.full_name()})"