# controllers/employee_controller.py
# Controller is responsible for:
#   1. Receiving the HTTP request
#   2. Reading the JSON body  (FastAPI reads it automatically via Body(...))
#   3. Basic validation (required fields)
#   4. Calling the Service
#   5. Returning ApiResponse (standard format for every response)

from fastapi import APIRouter, Depends, Body
from app.db.database import Database, get_db
from app.services.employee_service import EmployeeService
from app.utils.api_response import ApiResponse

router = APIRouter(prefix="/employees", tags=["Employees"])


def get_service(db: Database = Depends(get_db)):
    return EmployeeService(db)


# ── POST /api/v1/employees  →  Create a new employee ─────────────────────────
@router.post("/")
def create_employee(data: dict = Body(...), service: EmployeeService = Depends(get_service)):
    print(f"[EmployeeController] POST /employees  body={data}")

    for field in ("first_name", "last_name", "email"):
        if not data.get(field):
            return ApiResponse.validation_error(f"'{field}' is required")

    return service.create(data)


# ── GET /api/v1/employees  →  Get all employees ───────────────────────────────
@router.get("/")
def get_all_employees(service: EmployeeService = Depends(get_service)):
    print("[EmployeeController] GET /employees")
    return service.get_all()


# ── GET /api/v1/employees/department/{dept}  →  Filter by department ──────────
@router.get("/department/{dept}")
def get_by_department(dept: str, service: EmployeeService = Depends(get_service)):
    print(f"[EmployeeController] GET /employees/department/{dept}")
    return service.get_by_department(dept)


# ── GET /api/v1/employees/{eid}  →  Get one employee ─────────────────────────
@router.get("/{eid}")
def get_employee(eid: int, service: EmployeeService = Depends(get_service)):
    print(f"[EmployeeController] GET /employees/{eid}")
    return service.get_by_id(eid)


# ── PUT /api/v1/employees/{eid}  →  Update an employee ───────────────────────
@router.put("/{eid}")
def update_employee(eid: int, data: dict = Body(...), service: EmployeeService = Depends(get_service)):
    print(f"[EmployeeController] PUT /employees/{eid}  body={data}")
    return service.update(eid, data)


# ── DELETE /api/v1/employees/{eid}  →  Delete an employee ────────────────────
@router.delete("/{eid}")
def delete_employee(eid: int, service: EmployeeService = Depends(get_service)):
    print(f"[EmployeeController] DELETE /employees/{eid}")
    return service.delete(eid)
