# models/user_model.py

class User:

    def __init__(self):
        self._id         = None
        self._username   = None
        self._password   = None
        self._full_name  = None
        self._email      = None
        self._role       = None
        self._status     = "Active"
        self._created_at = None
        self._updated_at = None
        self._is_active  = True

    def get_id(self):           return self._id
    def set_id(self, v):        self._id = v

    def get_username(self):     return self._username
    def set_username(self, v):  self._username = v

    def get_password(self):     return self._password
    def set_password(self, v):  self._password = v

    def get_full_name(self):    return self._full_name
    def set_full_name(self, v): self._full_name = v

    def get_email(self):        return self._email
    def set_email(self, v):     self._email = v

    def get_role(self):         return self._role
    def set_role(self, v):      self._role = v

    def get_status(self):       return self._status
    def set_status(self, v):    self._status = v

    def get_created_at(self):   return self._created_at
    def set_created_at(self, v): self._created_at = v

    def get_updated_at(self):   return self._updated_at
    def set_updated_at(self, v): self._updated_at = v

    def get_is_active(self):    return self._is_active
    def set_is_active(self, v): self._is_active = v

    def to_dict(self):
        return {
            "id":         self._id,
            "username":   self._username,
            "full_name":  self._full_name,
            "email":      self._email,
            "role":       self._role,
            "status":     self._status,
            "created_at": self._created_at.isoformat() if self._created_at else None,
            "updated_at": self._updated_at.isoformat() if self._updated_at else None,
            "is_active":  self._is_active
            # password intentionally excluded from response
        }

    def __repr__(self):
        return f"User(id={self._id}, username={self._username})"