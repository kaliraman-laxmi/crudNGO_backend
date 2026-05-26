# models/volunteer_model.py

class Volunteer:

    def __init__(self):
        self._id                = None
        self._first_name        = None
        self._last_name         = None
        self._gender            = None
        self._dob               = None
        self._phone             = None
        self._email             = None
        self._address           = None
        self._skills            = None
        self._availability_days = None
        self._timing            = None
        self._id_proof          = None
        self._status            = "Active"
        self._notes             = None
        self._created_at        = None
        self._updated_at        = None
        self._is_active         = True

    def get_id(self):                   return self._id
    def set_id(self, v):                self._id = v

    def get_first_name(self):           return self._first_name
    def set_first_name(self, v):        self._first_name = v

    def get_last_name(self):            return self._last_name
    def set_last_name(self, v):         self._last_name = v

    def get_gender(self):               return self._gender
    def set_gender(self, v):            self._gender = v

    def get_dob(self):                  return self._dob
    def set_dob(self, v):               self._dob = v

    def get_phone(self):                return self._phone
    def set_phone(self, v):             self._phone = v

    def get_email(self):                return self._email
    def set_email(self, v):             self._email = v

    def get_address(self):              return self._address
    def set_address(self, v):           self._address = v

    def get_skills(self):               return self._skills
    def set_skills(self, v):            self._skills = v

    def get_availability_days(self):    return self._availability_days
    def set_availability_days(self, v): self._availability_days = v

    def get_timing(self):               return self._timing
    def set_timing(self, v):            self._timing = v

    def get_id_proof(self):             return self._id_proof
    def set_id_proof(self, v):          self._id_proof = v

    def get_status(self):               return self._status
    def set_status(self, v):            self._status = v

    def get_notes(self):                return self._notes
    def set_notes(self, v):             self._notes = v

    def get_created_at(self):           return self._created_at
    def set_created_at(self, v):        self._created_at = v

    def get_updated_at(self):           return self._updated_at
    def set_updated_at(self, v):        self._updated_at = v

    def get_is_active(self):            return self._is_active
    def set_is_active(self, v):         self._is_active = v

    def full_name(self):
        return f"{self._first_name} {self._last_name}"

    def to_dict(self):
        return {
            "id":                self._id,
            "first_name":        self._first_name,
            "last_name":         self._last_name,
            "gender":            self._gender,
            "dob":               self._dob.isoformat() if self._dob else None,
            "phone":             self._phone,
            "email":             self._email,
            "address":           self._address,
            "skills":            self._skills,
            "availability_days": self._availability_days,
            "timing":            self._timing,
            "id_proof":          self._id_proof,
            "status":            self._status,
            "notes":             self._notes,
            "created_at":        self._created_at.isoformat() if self._created_at else None,
            "updated_at":        self._updated_at.isoformat() if self._updated_at else None,
            "is_active":         self._is_active
        }

    def __repr__(self):
        return f"Volunteer(id={self._id}, name={self.full_name()})"