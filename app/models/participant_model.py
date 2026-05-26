class Participant:

    def __init__(self):
        self._participant_id      = None
        self._participant_name    = None
        self._participant_phone   = None
        self._participant_email   = None
        self._participant_aadhaar = None
        self._participant_address = None
        self._participant_type    = None
        self._registration_date   = None
        self._is_active           = True

    def get_participant_id(self):           return self._participant_id
    def set_participant_id(self, v):        self._participant_id = v

    def get_participant_name(self):         return self._participant_name
    def set_participant_name(self, v):      self._participant_name = v

    def get_participant_phone(self):        return self._participant_phone
    def set_participant_phone(self, v):     self._participant_phone = v

    def get_participant_email(self):        return self._participant_email
    def set_participant_email(self, v):     self._participant_email = v

    def get_participant_aadhaar(self):      return self._participant_aadhaar
    def set_participant_aadhaar(self, v):   self._participant_aadhaar = v

    def get_participant_address(self):      return self._participant_address
    def set_participant_address(self, v):   self._participant_address = v

    def get_participant_type(self):         return self._participant_type
    def set_participant_type(self, v):      self._participant_type = v

    def get_registration_date(self):        return self._registration_date
    def set_registration_date(self, v):     self._registration_date = v

    def get_is_active(self):                return self._is_active
    def set_is_active(self, v):             self._is_active = v

    def to_dict(self):
        return {
            "participant_id":      self._participant_id,
            "participant_name":    self._participant_name,
            "participant_phone":   self._participant_phone,
            "participant_email":   self._participant_email,
            "participant_aadhaar": self._participant_aadhaar,
            "participant_address": self._participant_address,
            "participant_type":    self._participant_type,
            "registration_date":   self._registration_date.isoformat() if self._registration_date else None,
            "is_active":           self._is_active,
        }

    def __repr__(self):
        return f"Participant(id={self._participant_id}, name={self._participant_name})"