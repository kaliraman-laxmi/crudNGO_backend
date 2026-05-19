# models/donation_model.py
# This is our Donation class - like a blueprint for a Donation object
# We store data in private variables (_variable) and access them using getter/setter

class Donation:

    def __init__(self):
        # Private variables - we don't access these directly from outside
        self._id                = None
        self._donor_type        = None
        self._donor_name        = None
        self._donation_date     = None
        self._donation_category = None
        self._amount            = None
        self._payment_method    = None
        self._transaction_id    = None
        self._receipt_required  = None
        self._receipt_number    = None
        self._email_donor       = None
        self._notes             = None
        self._created_at        = None
        self._updated_at        = None
        self._is_active         = True

    # ---------- id ----------

    def get_id(self):
        return self._id

    def set_id(self, id):
        self._id = id

    # ---------- donor_type ----------

    def get_donor_type(self):
        return self._donor_type

    def set_donor_type(self, donor_type):
        self._donor_type = donor_type

    # ---------- donor_name ----------

    def get_donor_name(self):
        return self._donor_name

    def set_donor_name(self, donor_name):
        self._donor_name = donor_name

    # ---------- donation_date ----------

    def get_donation_date(self):
        return self._donation_date

    def set_donation_date(self, donation_date):
        self._donation_date = donation_date

    # ---------- donation_category ----------

    def get_donation_category(self):
        return self._donation_category

    def set_donation_category(self, donation_category):
        self._donation_category = donation_category

    # ---------- amount ----------

    def get_amount(self):
        return self._amount

    def set_amount(self, amount):
        self._amount = amount

    # ---------- payment_method ----------

    def get_payment_method(self):
        return self._payment_method

    def set_payment_method(self, payment_method):
        self._payment_method = payment_method

    # ---------- transaction_id ----------

    def get_transaction_id(self):
        return self._transaction_id

    def set_transaction_id(self, transaction_id):
        self._transaction_id = transaction_id

    # ---------- receipt_required ----------

    def get_receipt_required(self):
        return self._receipt_required

    def set_receipt_required(self, receipt_required):
        self._receipt_required = receipt_required

    # ---------- receipt_number ----------

    def get_receipt_number(self):
        return self._receipt_number

    def set_receipt_number(self, receipt_number):
        self._receipt_number = receipt_number

    # ---------- email_donor ----------

    def get_email_donor(self):
        return self._email_donor

    def set_email_donor(self, email_donor):
        self._email_donor = email_donor

    # ---------- notes ----------

    def get_notes(self):
        return self._notes

    def set_notes(self, notes):
        self._notes = notes

    # ---------- created_at ----------

    def get_created_at(self):
        return self._created_at

    def set_created_at(self, created_at):
        self._created_at = created_at

    # ---------- updated_at ----------

    def get_updated_at(self):
        return self._updated_at

    def set_updated_at(self, updated_at):
        self._updated_at = updated_at

    # ---------- is_active ----------

    def get_is_active(self):
        return self._is_active

    def set_is_active(self, is_active):
        self._is_active = is_active


    # ---------- donor_type and donor_name helper ----------

    def full_donor_name(self):
        return f"{self._donor_type} {self._donor_name}"

    # ---------- to_dict ----------
    # Converts Donation object to a dictionary so we can send it as JSON response

    def to_dict(self):
        return {
            "id": self._id,
            "donor_type": self._donor_type,
            "donor_name": self._donor_name,
            "donation_date": self._donation_date.isoformat() if self._donation_date else None,
            "donation_category": self._donation_category,
            "amount": float(self._amount) if self._amount is not None else None,
            "payment_method": self._payment_method,
            "transaction_id": self._transaction_id,
            "receipt_required": self._receipt_required,
            "receipt_number": self._receipt_number,
            "email_donor": self._email_donor,
            "notes": self._notes,
            "created_at": self._created_at.isoformat() if self._created_at else None,
            "updated_at": self._updated_at.isoformat() if self._updated_at else None,
            "is_active": self._is_active
        }

    def __repr__(self):
        return f"Donation(id={self._id}, name={self.full_donor_name()}, type={self._donor_type})"
