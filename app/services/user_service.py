# services/user_service.py

from app.db.database import Database
from app.models.user_model import User
from app.utils.api_response import ApiResponse


class UserService:

    def __init__(self, db: Database):
        self.db = db
        print("[UserService] Initialized")

    def _row_to_user(self, row):
        u = User()
        u.set_id(row["id"])
        u.set_username(row["username"])
        u.set_password(row["password"])
        u.set_full_name(row["full_name"])
        u.set_email(row["email"])
        u.set_role(row["role"])
        u.set_status(row["status"])
        u.set_created_at(row["created_at"])
        u.set_updated_at(row["updated_at"])
        u.set_is_active(row["is_active"])
        print(f"[UserService] Row mapped -> {u}")
        return u

    def _find_by_uid(self, uid):
        row = self.db.one(
            """SELECT id, username, password, full_name, email, role, status,
                      created_at, updated_at, is_active
               FROM users WHERE id = %s AND is_active = 1""",
            (uid,)
        )
        if not row:
            print(f"[UserService] User id={uid} NOT FOUND or inactive")
            return None
        return self._row_to_user(row)

    # -----------------------------------------------------------------------
    # CREATE
    # -----------------------------------------------------------------------
    def create(self, data):
        print(f"[UserService] create() called")

        # Check duplicate username
        existing = self.db.one(
            "SELECT id FROM users WHERE username = %s AND is_active = 1",
            (data.get("username"),)
        )
        if existing:
            return ApiResponse.conflict("Username already exists")

        # Check duplicate email
        existing_email = self.db.one(
            "SELECT id FROM users WHERE email = %s AND is_active = 1",
            (data.get("email"),)
        )
        if existing_email:
            return ApiResponse.conflict("Email already exists")

        u = User()
        u.set_username(data.get("username"))
        u.set_password(data.get("password"))   # store plain for now; hash in production
        u.set_full_name(data.get("full_name"))
        u.set_email(data.get("email"))
        u.set_role(data.get("role"))
        u.set_status(data.get("status", "Active"))

        new_id = self.db.run(
            """INSERT INTO users (username, password, full_name, email, role, status)
               VALUES (%s, %s, %s, %s, %s, %s)""",
            (
                u.get_username(), u.get_password(), u.get_full_name(),
                u.get_email(), u.get_role(), u.get_status()
            )
        )
        saved = self._find_by_uid(new_id)
        return ApiResponse.created(data=saved.to_dict(), message="User created successfully")

    # -----------------------------------------------------------------------
    # GET ALL
    # -----------------------------------------------------------------------
    def get_all(self):
        print("[UserService] get_all() called")
        rows = self.db.all(
            """SELECT id, username, password, full_name, email, role, status,
                      created_at, updated_at, is_active
               FROM users WHERE is_active = 1"""
        )
        result = [self._row_to_user(row).to_dict() for row in rows]
        return ApiResponse.success(data=result, message=f"{len(result)} users retrieved")

    # -----------------------------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------------------------
    def get_by_uid(self, uid):
        print(f"[UserService] get_by_uid({uid}) called")
        u = self._find_by_uid(uid)
        if not u:
            return ApiResponse.not_found(f"User with id={uid} not found")
        return ApiResponse.success(data=u.to_dict(), message="User retrieved successfully")

    # -----------------------------------------------------------------------
    # UPDATE
    # -----------------------------------------------------------------------
    def update(self, uid, data):
        print(f"[UserService] update({uid}) called")
        u = self._find_by_uid(uid)
        if not u:
            return ApiResponse.not_found(f"User with id={uid} not found")

        if data.get("username")  is not None: u.set_username(data["username"])
        if data.get("password")  is not None: u.set_password(data["password"])
        if data.get("full_name") is not None: u.set_full_name(data["full_name"])
        if data.get("email")     is not None: u.set_email(data["email"])
        if data.get("role")      is not None: u.set_role(data["role"])
        if data.get("status")    is not None: u.set_status(data["status"])
        if data.get("is_active") is not None: u.set_is_active(data["is_active"])

        self.db.run(
            """UPDATE users
               SET username=%s, password=%s, full_name=%s, email=%s,
                   role=%s, status=%s, is_active=%s
               WHERE id=%s""",
            (
                u.get_username(), u.get_password(), u.get_full_name(),
                u.get_email(), u.get_role(), u.get_status(),
                u.get_is_active(), uid
            )
        )
        updated = self._find_by_uid(uid)
        return ApiResponse.success(data=updated.to_dict(), message="User updated successfully")

    # -----------------------------------------------------------------------
    # DELETE (soft delete)
    # -----------------------------------------------------------------------
    def delete(self, uid):
        print(f"[UserService] delete({uid}) called")
        u = self._find_by_uid(uid)
        if not u:
            return ApiResponse.not_found(f"User with id={uid} not found")
        self.db.run("UPDATE users SET is_active = 0 WHERE id = %s", (uid,))
        return ApiResponse.success(message=f"User '{u.get_username()}' deleted successfully")