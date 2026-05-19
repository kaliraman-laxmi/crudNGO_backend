# services/user_service.py
#
# HOW IT WORKS (explain to students):
#
#   Step 1 → Controller receives raw JSON from HTTP request
#   Step 2 → Controller calls UserService and passes the raw data (dict)
#   Step 3 → UserService creates a User object and fills it using setters
#   Step 4 → UserService calls Database with the User object's values
#   Step 5 → Database runs the SQL query
#   Step 6 → Result comes back as a dict row from DB
#   Step 7 → UserService creates a User object from that row using setters
#   Step 8 → UserService returns ApiResponse.success(user.to_dict())
#   Step 9 → Controller sends it back as standard JSON response

from app.db.database import Database
from app.models.user_model import User
from app.utils.api_response import ApiResponse


class UserService:

    def __init__(self, db: Database):
        self.db = db
        print("[UserService] Initialized")

    # -----------------------------------------------------------------------
    # Private helper: turn a DB row (dict) into a User object using setters
    # -----------------------------------------------------------------------
    def _row_to_user(self, row):
        user = User()
        user.set_id(row["id"])
        user.set_username(row["username"])
        user.set_email(row["email"])
        user.set_password(row["password"])
        user.set_is_active(row["is_active"])
        user.set_created_at(row["created_at"])
        print(f"[UserService] Row mapped to object -> {user}")
        return user

    # -----------------------------------------------------------------------
    # Private helper: fetch user by id, return None if not found
    # -----------------------------------------------------------------------
    def _find_by_id(self, uid):
        row = self.db.one(
            "SELECT id, username, email, password, is_active, created_at FROM users WHERE id = %s",
            (uid,)
        )
        if not row:
            print(f"[UserService] User id={uid} NOT FOUND")
            return None
        return self._row_to_user(row)

    # -----------------------------------------------------------------------
    # CREATE
    # -----------------------------------------------------------------------
    def create(self, data):
        print(f"[UserService] create() called with data={data}")

        # Check if email already exists
        existing = self.db.one("SELECT id FROM users WHERE email = %s", (data.get("email"),))
        if existing:
            return ApiResponse.conflict("Email already exists")

        # Step 1: Create User object
        user = User()

        # Step 2: Fill User object using setters
        user.set_username(data.get("username"))
        user.set_email(data.get("email"))
        user.set_password(data.get("password"))
        print(f"[UserService] User object ready -> {user}")

        # Step 3: Pass User object values to Database
        new_id = self.db.run(
            "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)",
            (user.get_username(), user.get_email(), user.get_password())
        )

        # Step 4: Fetch saved record and return as ApiResponse
        saved_user = self._find_by_id(new_id)
        print(f"[UserService] create() done -> {saved_user}")
        return ApiResponse.created(data=saved_user.to_dict(), message="User created successfully")

    # -----------------------------------------------------------------------
    # GET ALL
    # -----------------------------------------------------------------------
    def get_all(self):
        print("[UserService] get_all() called")

        rows = self.db.all(
            "SELECT id, username, email, password, is_active, created_at FROM users"
        )

        result = []
        for row in rows:
            user = self._row_to_user(row)
            result.append(user.to_dict())

        print(f"[UserService] get_all() returning {len(result)} users")
        return ApiResponse.success(data=result, message=f"{len(result)} users retrieved")

    # -----------------------------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------------------------
    def get_by_id(self, uid):
        print(f"[UserService] get_by_id({uid}) called")

        user = self._find_by_id(uid)
        if not user:
            return ApiResponse.not_found(f"User with id={uid} not found")

        return ApiResponse.success(data=user.to_dict(), message="User retrieved successfully")

    # -----------------------------------------------------------------------
    # UPDATE
    # -----------------------------------------------------------------------
    def update(self, uid, data):
        print(f"[UserService] update({uid}) called with data={data}")

        user = self._find_by_id(uid)
        if not user:
            return ApiResponse.not_found(f"User with id={uid} not found")

        print(f"[UserService] Existing user -> {user}")

        # Apply only the fields that were sent using setters
        if data.get("username")  is not None: user.set_username(data["username"])
        if data.get("email")     is not None: user.set_email(data["email"])
        if data.get("password")  is not None: user.set_password(data["password"])
        if data.get("is_active") is not None: user.set_is_active(data["is_active"])

        print(f"[UserService] Updated user object -> {user}")

        self.db.run(
            "UPDATE users SET username = %s, email = %s, password = %s, is_active = %s WHERE id = %s",
            (user.get_username(), user.get_email(), user.get_password(), user.get_is_active(), uid)
        )

        updated_user = self._find_by_id(uid)
        print(f"[UserService] update() done -> {updated_user}")
        return ApiResponse.success(data=updated_user.to_dict(), message="User updated successfully")

    # -----------------------------------------------------------------------
    # DELETE
    # -----------------------------------------------------------------------
    def delete(self, uid):
        print(f"[UserService] delete({uid}) called")

        user = self._find_by_id(uid)
        if not user:
            return ApiResponse.not_found(f"User with id={uid} not found")

        self.db.run("DELETE FROM users WHERE id = %s", (uid,))
        print(f"[UserService] Deleted -> {user}")
        return ApiResponse.success(message=f"User '{user.get_username()}' deleted successfully")
