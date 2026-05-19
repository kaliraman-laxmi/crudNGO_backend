# services/employee_service.py
#
# HOW IT WORKS (explain to students):
#
#   Step 1 -> Controller receives raw JSON from HTTP request
#   Step 2 -> Controller calls EmployeeService and passes the raw data (dict)
#   Step 3 -> EmployeeService creates an Employee object and fills it using setters
#   Step 4 -> EmployeeService calls Database with the Employee object's values
#   Step 5 -> Database runs the SQL query
#   Step 6 -> Result comes back as a dict row from DB
#   Step 7 -> EmployeeService creates an Employee object from that row using setters
#   Step 8 -> EmployeeService returns ApiResponse.success(employee.to_dict())
#   Step 9 -> Controller sends it back as standard JSON response

from app.db.database import Database
from app.models.employee_model import Employee
from app.utils.api_response import ApiResponse


class EmployeeService:

    def __init__(self, db: Database):
        self.db = db
        print("[EmployeeService] Initialized")

    # -----------------------------------------------------------------------
    # Private helper: turn a DB row (dict) into an Employee object using setters
    # -----------------------------------------------------------------------
    def _row_to_employee(self, row):
        emp = Employee()
        emp.set_id(row["id"])
        emp.set_first_name(row["first_name"])
        emp.set_last_name(row["last_name"])
        emp.set_email(row["email"])
        emp.set_phone(row["phone"])
        emp.set_department(row["department"])
        emp.set_position(row["position"])
        emp.set_salary(row["salary"])
        emp.set_is_active(row["is_active"])
        emp.set_created_at(row["created_at"])
        print(f"[EmployeeService] Row mapped to object -> {emp}")
        return emp

    # -----------------------------------------------------------------------
    # Private helper: fetch employee by id, return None if not found
    # -----------------------------------------------------------------------
    def _find_by_id(self, eid):
        row = self.db.one(
            """SELECT id, first_name, last_name, email, phone,
                      department, position, salary, is_active, created_at
               FROM employees WHERE id = %s""",
            (eid,)
        )
        if not row:
            print(f"[EmployeeService] Employee id={eid} NOT FOUND")
            return None
        return self._row_to_employee(row)

    # -----------------------------------------------------------------------
    # CREATE
    # -----------------------------------------------------------------------
    def create(self, data):
        print(f"[EmployeeService] create() called with data={data}")

        # Check if email already exists
        existing = self.db.one("SELECT id FROM employees WHERE email = %s", (data.get("email"),))
        if existing:
            return ApiResponse.conflict("Employee email already exists")

        # Step 1: Create Employee object
        emp = Employee()

        # Step 2: Fill Employee object using setters
        emp.set_first_name(data.get("first_name"))
        emp.set_last_name(data.get("last_name"))
        emp.set_email(data.get("email"))
        emp.set_phone(data.get("phone"))
        emp.set_department(data.get("department"))
        emp.set_position(data.get("position"))
        emp.set_salary(data.get("salary"))
        print(f"[EmployeeService] Employee object ready -> {emp}")

        # Step 3: Pass Employee object values to Database
        new_id = self.db.run(
            """INSERT INTO employees (first_name, last_name, email, phone, department, position, salary)
               VALUES (%s, %s, %s, %s, %s, %s, %s)""",
            (
                emp.get_first_name(), emp.get_last_name(), emp.get_email(),
                emp.get_phone(),      emp.get_department(), emp.get_position(),
                emp.get_salary()
            )
        )

        # Step 4: Fetch saved record and return as ApiResponse
        saved_emp = self._find_by_id(new_id)
        print(f"[EmployeeService] create() done -> {saved_emp}")
        return ApiResponse.created(data=saved_emp.to_dict(), message="Employee created successfully")

    # -----------------------------------------------------------------------
    # GET ALL
    # -----------------------------------------------------------------------
    def get_all(self):
        print("[EmployeeService] get_all() called")

        rows = self.db.all(
            """SELECT id, first_name, last_name, email, phone,
                      department, position, salary, is_active, created_at
               FROM employees"""
        )

        result = []
        for row in rows:
            emp = self._row_to_employee(row)
            result.append(emp.to_dict())

        print(f"[EmployeeService] get_all() returning {len(result)} employees")
        return ApiResponse.success(data=result, message=f"{len(result)} employees retrieved")

    # -----------------------------------------------------------------------
    # GET BY ID
    # -----------------------------------------------------------------------
    def get_by_id(self, eid):
        print(f"[EmployeeService] get_by_id({eid}) called")

        emp = self._find_by_id(eid)
        if not emp:
            return ApiResponse.not_found(f"Employee with id={eid} not found")

        return ApiResponse.success(data=emp.to_dict(), message="Employee retrieved successfully")

    # -----------------------------------------------------------------------
    # GET BY DEPARTMENT
    # -----------------------------------------------------------------------
    def get_by_department(self, dept):
        print(f"[EmployeeService] get_by_department('{dept}') called")

        rows = self.db.all(
            """SELECT id, first_name, last_name, email, phone,
                      department, position, salary, is_active, created_at
               FROM employees WHERE department = %s""",
            (dept,)
        )

        result = []
        for row in rows:
            emp = self._row_to_employee(row)
            result.append(emp.to_dict())

        print(f"[EmployeeService] get_by_department() returning {len(result)} employees")
        return ApiResponse.success(data=result, message=f"{len(result)} employees in '{dept}'")

    # -----------------------------------------------------------------------
    # UPDATE
    # -----------------------------------------------------------------------
    def update(self, eid, data):
        print(f"[EmployeeService] update({eid}) called with data={data}")

        emp = self._find_by_id(eid)
        if not emp:
            return ApiResponse.not_found(f"Employee with id={eid} not found")

        print(f"[EmployeeService] Existing employee -> {emp}")

        # Apply only the fields that were sent using setters
        if data.get("first_name") is not None: emp.set_first_name(data["first_name"])
        if data.get("last_name")  is not None: emp.set_last_name(data["last_name"])
        if data.get("email")      is not None: emp.set_email(data["email"])
        if data.get("phone")      is not None: emp.set_phone(data["phone"])
        if data.get("department") is not None: emp.set_department(data["department"])
        if data.get("position")   is not None: emp.set_position(data["position"])
        if data.get("salary")     is not None: emp.set_salary(data["salary"])
        if data.get("is_active")  is not None: emp.set_is_active(data["is_active"])

        print(f"[EmployeeService] Updated employee object -> {emp}")

        self.db.run(
            """UPDATE employees
               SET first_name = %s, last_name = %s, email = %s, phone = %s,
                   department = %s, position = %s, salary = %s, is_active = %s
               WHERE id = %s""",
            (
                emp.get_first_name(), emp.get_last_name(), emp.get_email(),
                emp.get_phone(),      emp.get_department(), emp.get_position(),
                emp.get_salary(),     emp.get_is_active(), eid
            )
        )

        updated_emp = self._find_by_id(eid)
        print(f"[EmployeeService] update() done -> {updated_emp}")
        return ApiResponse.success(data=updated_emp.to_dict(), message="Employee updated successfully")

    # -----------------------------------------------------------------------
    # DELETE
    # -----------------------------------------------------------------------
    def delete(self, eid):
        print(f"[EmployeeService] delete({eid}) called")

        emp = self._find_by_id(eid)
        if not emp:
            return ApiResponse.not_found(f"Employee with id={eid} not found")

        self.db.run("DELETE FROM employees WHERE id = %s", (eid,))
        print(f"[EmployeeService] Deleted -> {emp}")
        return ApiResponse.success(message=f"Employee '{emp.full_name()}' deleted successfully")
