class Receipt:

    def __init__(self):
        self._id             = None
        self._receipt_number = None
        self._donation_id    = None
        self._donor_name     = None
        self._amount         = None
        self._issue_date     = None
        self._generated_by   = "Admin"
        self._created_at     = None
        self._updated_at     = None
        self._is_active      = True

    def get_id(self):               return self._id
    def set_id(self, v):            self._id = v

    def get_receipt_number(self):       return self._receipt_number
    def set_receipt_number(self, v):    self._receipt_number = v

    def get_donation_id(self):          return self._donation_id
    def set_donation_id(self, v):       self._donation_id = v

    def get_donor_name(self):           return self._donor_name
    def set_donor_name(self, v):        self._donor_name = v

    def get_amount(self):               return self._amount
    def set_amount(self, v):            self._amount = v

    def get_issue_date(self):           return self._issue_date
    def set_issue_date(self, v):        self._issue_date = v

    def get_generated_by(self):         return self._generated_by
    def set_generated_by(self, v):      self._generated_by = v

    def get_created_at(self):           return self._created_at
    def set_created_at(self, v):        self._created_at = v

    def get_updated_at(self):           return self._updated_at
    def set_updated_at(self, v):        self._updated_at = v

    def get_is_active(self):            return self._is_active
    def set_is_active(self, v):         self._is_active = v

    def to_dict(self):
        return {
            "id":             self._id,
            "receipt_number": self._receipt_number,
            "donation_id":    self._donation_id,
            "donor_name":     self._donor_name,
            "amount":         float(self._amount) if self._amount is not None else None,
            "issue_date":     self._issue_date.isoformat() if self._issue_date else None,
            "generated_by":   self._generated_by,
            "created_at":     self._created_at.isoformat() if self._created_at else None,
            "updated_at":     self._updated_at.isoformat() if self._updated_at else None,
            "is_active":      self._is_active,
        }

    def __repr__(self):
        return f"Receipt(id={self._id}, number={self._receipt_number}, donation_id={self._donation_id})"