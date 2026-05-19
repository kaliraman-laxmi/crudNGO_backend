# models/employee_model.py
# This is our Employee class - like a blueprint for an Employee object
# We store data in private variables (_variable) and access them using getter/setter

class Employee:

    def __init__(self):
        # Private variables - we don't access these directly from outside
        self._id         = None
        self._first_name = None
        self._last_name  = None
        self._email      = None
        self._phone      = None
        self._department = None
        self._position   = None
        self._salary     = None
        self._is_active  = True
        self._created_at = None

    # ---------- id ----------

    def get_id(self):
        return self._id

    def set_id(self, id):
        self._id = id

    # ---------- first_name ----------

    def get_first_name(self):
        return self._first_name

    def set_first_name(self, first_name):
        self._first_name = first_name

    # ---------- last_name ----------

    def get_last_name(self):
        return self._last_name

    def set_last_name(self, last_name):
        self._last_name = last_name

    # ---------- email ----------

    def get_email(self):
        return self._email

    def set_email(self, email):
        self._email = email

    # ---------- phone ----------

    def get_phone(self):
        return self._phone

    def set_phone(self, phone):
        self._phone = phone

    # ---------- department ----------

    def get_department(self):
        return self._department

    def set_department(self, department):
        self._department = department

    # ---------- position ----------

    def get_position(self):
        return self._position

    def set_position(self, position):
        self._position = position

    # ---------- salary ----------

    def get_salary(self):
        return self._salary

    def set_salary(self, salary):
        self._salary = salary

    # ---------- is_active ----------

    def get_is_active(self):
        return self._is_active

    def set_is_active(self, is_active):
        self._is_active = is_active

    # ---------- created_at ----------

    def get_created_at(self):
        return self._created_at

    def set_created_at(self, created_at):
        self._created_at = created_at

    # ---------- full_name helper ----------

    def full_name(self):
        return f"{self._first_name} {self._last_name}"

    # ---------- to_dict ----------
    # Converts Employee object to a dictionary so we can send it as JSON response

    def to_dict(self):
        return {
            "id":         self._id,
            "first_name": self._first_name,
            "last_name":  self._last_name,
            "email":      self._email,
            "phone":      self._phone,
            "department": self._department,
            "position":   self._position,
            # "salary":     self._salary,
            "salary": float(self._salary) if self._salary is not None else None,
            "is_active":  self._is_active,
            "created_at": str(self._created_at) if self._created_at else None
        }

    def __repr__(self):
        return f"Employee(id={self._id}, name={self.full_name()}, dept={self._department})"
