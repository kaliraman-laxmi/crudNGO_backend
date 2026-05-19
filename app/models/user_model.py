# models/user_model.py
# This is our User class - like a blueprint for a User object
# We store data in private variables (_variable) and access them using getter/setter

class User:

    def __init__(self):
        # Private variables - we don't access these directly from outside
        self._id         = None
        self._username   = None
        self._email      = None
        self._password   = None
        self._is_active  = True
        self._created_at = None

    # ---------- id ----------

    def get_id(self):
        return self._id

    def set_id(self, id):
        self._id = id

    # ---------- username ----------

    def get_username(self):
        return self._username

    def set_username(self, username):
        self._username = username

    # ---------- email ----------

    def get_email(self):
        return self._email

    def set_email(self, email):
        self._email = email

    # ---------- password ----------

    def get_password(self):
        return self._password

    def set_password(self, password):
        self._password = password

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

    # ---------- to_dict ----------
    # Converts User object to a dictionary so we can send it as JSON response

    def to_dict(self):
        return {
            "id":         self._id,
            "username":   self._username,
            "email":      self._email,
            "is_active":  self._is_active,
            "created_at": str(self._created_at) if self._created_at else None
        }

    def __repr__(self):
        return f"User(id={self._id}, username={self._username}, email={self._email})"
