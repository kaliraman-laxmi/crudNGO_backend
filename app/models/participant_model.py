# models/participant_model.py
# This is our Participant class - like a blueprint for a Participant object
# We store data in private variables (_variable) and access them using getter/setter

class Participant:

    def __init__(self):
        # Private variables - we don't access these directly from outside
        self._participant_id        = None
        self._participant_name      = None
        self._participant_phone     = None
        self._participant_email     = None
        self._participant_aadhaar   = None
        self._participant_address   = None
        self._participant_type      = None
        self._registration_date     = None
        self._is_active             = True

    # ---------- participant_id ----------

    def get_participant_id(self):
        return self._participant_id

    def set_participant_id(self, participant_id):
        self._participant_id = participant_id

    # ---------- participant_name ----------

    def get_participant_name(self):
        return self._participant_name

    def set_participant_name(self, participant_name):
        self._participant_name = participant_name

    # ---------- participant_phone ----------

    def get_participant_phone(self):
        return self._participant_phone

    def set_participant_phone(self, participant_phone):
        self._participant_phone = participant_phone

    # ---------- participant_email ----------

    def get_participant_email(self):
        return self._participant_email

    def set_participant_email(self, participant_email):
        self._participant_email = participant_email

    # ---------- participant_aadhaar ----------

    def get_participant_aadhaar(self):
        return self._participant_aadhaar

    def set_participant_aadhaar(self, participant_aadhaar):
        self._participant_aadhaar = participant_aadhaar

    # ---------- participant_address ----------

    def get_participant_address(self):
        return self._participant_address

    def set_participant_address(self, participant_address):
        self._participant_address = participant_address

    # ---------- participant_type ----------

    def get_participant_type(self):
        return self._participant_type

    def set_participant_type(self, participant_type):
        self._participant_type = participant_type

    # ---------- registration_date ----------

    def get_registration_date(self):
        return self._registration_date

    def set_registration_date(self, registration_date):
        self._registration_date = registration_date

    # ---------- is_active ----------

    def get_is_active(self):
        return self._is_active

    def set_is_active(self, is_active):
        self._is_active = is_active


    # ---------- participant_type and participant_name helper ----------

    def full_participant_name(self):
        return f"{self._participant_type} {self._participant_name}"

    # ---------- to_dict ----------
    # Converts Participant object to a dictionary so we can send it as JSON response

    def to_dict(self):
        return {
            "participant_id"     : self._participant_id,
            "participant_name"    : self._participant_name,
            "participant_phone"   : self._participant_phone,
            "participant_email"   : self._participant_email,
            "participant_aadhaar" : self._participant_aadhaar,
            "participant_address" : self._participant_address,
            "participant_type"    : self._participant_type,
            "registration_date"   : self._registration_date.isoformat() if self._registration_date else None,
            "is_active"           : self._is_active
        }

    def __repr__(self):
        return f"Participant(id={self._participant_id}, name={self.full_participant_name()}, email={self._participant_email})"
