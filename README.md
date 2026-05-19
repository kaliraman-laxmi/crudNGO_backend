# Employee & User Management API

A simple REST API built with **FastAPI + MySQL** following MVC architecture.
No Pydantic. Pure Python classes with getter/setter methods.

---

## Tech Stack

| Tool | Version |
|------|---------|
| Python | 3.10+ |
| FastAPI | 0.111.0 |
| Uvicorn | 0.29.0 |
| MySQL Connector | 8.4.0 |
| MySQL Server | 8.0+ |

---

## Project Structure

```
mvc_app/
├── requirements.txt
└── app/
    ├── main.py                          ← App entry point
    ├── models/
    │   ├── user_model.py                ← User class (private fields + get/set)
    │   └── employee_model.py            ← Employee class (private fields + get/set)
    ├── services/
    │   ├── user_service.py              ← User business logic
    │   └── employee_service.py          ← Employee business logic
    ├── controllers/
    │   ├── user_controller.py           ← User HTTP routes
    │   └── employee_controller.py       ← Employee HTTP routes
    └── db/
        ├── database.py                  ← MySQL connection class
        └── init_db.py                   ← Create tables (run once)
```

---

## How Data Flows (MVC)

```
HTTP Request
    ↓
Controller        →  reads raw JSON body  →  plain dict
    ↓
Service           →  creates User/Employee object using setters
                  →  calls Database with object values
    ↓
Database          →  runs SQL query  →  returns dict row
    ↓
Service           →  maps row back to object using setters
                  →  calls object.to_dict()
    ↓
JSON Response
```

---

## Setup & Run

### Step 1 — Install dependencies
```bash
pip install -r requirements.txt
```

### Step 2 — Configure database
Open `app/db/database.py` and update `DB_CONFIG`:
```python
DB_CONFIG = {
    "host":     "localhost",
    "port":     3306,
    "user":     "root",
    "password": "La24@chry",   # ← change this
    "database": "company_db"
}
```

### Step 3 — Create tables (run once)
```bash
python -m app.db.init_db
```

### Step 4 — Start the server
```bash
uvicorn app.main:app --reload
```

Server runs at: **http://localhost:8000**

### Step 5 — Open Swagger UI (optional)
Visit **http://localhost:8000/docs** in your browser.

---

## API Base URL

```
http://localhost:8000/api/v1
```

---
---

# USER API

Base path: `/api/v1/users`

---

## 1. Create User

| Field | Value |
|-------|-------|
| Method | `POST` |
| URL | `http://localhost:8000/api/v1/users` |

**Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
    "username": "john_doe",
    "email": "john@example.com",
    "password": "pass1234"
}
```

**Success Response — 201 Created:**
```json
{
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "is_active": true,
    "created_at": "2024-06-01 10:00:00"
}
```

**Error — 422 Missing field:**
```json
{
    "detail": "'username' is required"
}
```

**Error — 409 Email already exists:**
```json
{
    "detail": "Email already exists"
}
```

---

## 2. Get All Users

| Field | Value |
|-------|-------|
| Method | `GET` |
| URL | `http://localhost:8000/api/v1/users` |

**No body / headers needed.**

**Success Response — 200 OK:**
```json
[
    {
        "id": 1,
        "username": "john_doe",
        "email": "john@example.com",
        "is_active": true,
        "created_at": "2024-06-01 10:00:00"
    },
    {
        "id": 2,
        "username": "jane_smith",
        "email": "jane@example.com",
        "is_active": true,
        "created_at": "2024-06-02 11:30:00"
    }
]
```

---

## 3. Get User by ID

| Field | Value |
|-------|-------|
| Method | `GET` |
| URL | `http://localhost:8000/api/v1/users/1` |

Replace `1` with the actual user ID.

**Success Response — 200 OK:**
```json
{
    "id": 1,
    "username": "john_doe",
    "email": "john@example.com",
    "is_active": true,
    "created_at": "2024-06-01 10:00:00"
}
```

**Error — 404 Not Found:**
```json
{
    "detail": "User not found"
}
```

---

## 4. Update User

| Field | Value |
|-------|-------|
| Method | `PUT` |
| URL | `http://localhost:8000/api/v1/users/1` |

Replace `1` with the actual user ID.

**Headers:**
```
Content-Type: application/json
```

**Request Body (send only fields you want to update):**
```json
{
    "username": "john_updated",
    "email": "john_new@example.com",
    "password": "newpass999",
    "is_active": false
}
```

> You can send just one field too:
```json
{
    "username": "john_updated"
}
```

**Success Response — 200 OK:**
```json
{
    "id": 1,
    "username": "john_updated",
    "email": "john_new@example.com",
    "is_active": false,
    "created_at": "2024-06-01 10:00:00"
}
```

---

## 5. Delete User

| Field | Value |
|-------|-------|
| Method | `DELETE` |
| URL | `http://localhost:8000/api/v1/users/1` |

Replace `1` with the actual user ID.

**No body needed.**

**Success Response — 200 OK:**
```json
{
    "message": "User 'john_doe' deleted successfully"
}
```

**Error — 404 Not Found:**
```json
{
    "detail": "User not found"
}
```

---
---

# EMPLOYEE API

Base path: `/api/v1/employees`

---

## 1. Create Employee

| Field | Value |
|-------|-------|
| Method | `POST` |
| URL | `http://localhost:8000/api/v1/employees` |

**Headers:**
```
Content-Type: application/json
```

**Request Body:**
```json
{
    "first_name": "Alice",
    "last_name": "Johnson",
    "email": "alice@company.com",
    "phone": "9876543210",
    "department": "Engineering",
    "position": "Software Engineer",
    "salary": 75000.00
}
```

> `phone`, `department`, `position`, `salary` are optional.

**Minimal request (only required fields):**
```json
{
    "first_name": "Bob",
    "last_name": "Smith",
    "email": "bob@company.com"
}
```

**Success Response — 201 Created:**
```json
{
    "id": 1,
    "first_name": "Alice",
    "last_name": "Johnson",
    "email": "alice@company.com",
    "phone": "9876543210",
    "department": "Engineering",
    "position": "Software Engineer",
    "salary": 75000.0,
    "is_active": true,
    "created_at": "2024-06-01 10:00:00"
}
```

**Error — 422 Missing field:**
```json
{
    "detail": "'first_name' is required"
}
```

**Error — 409 Email already exists:**
```json
{
    "detail": "Employee email already exists"
}
```

---

## 2. Get All Employees

| Field | Value |
|-------|-------|
| Method | `GET` |
| URL | `http://localhost:8000/api/v1/employees` |

**No body / headers needed.**

**Success Response — 200 OK:**
```json
[
    {
        "id": 1,
        "first_name": "Alice",
        "last_name": "Johnson",
        "email": "alice@company.com",
        "phone": "9876543210",
        "department": "Engineering",
        "position": "Software Engineer",
        "salary": 75000.0,
        "is_active": true,
        "created_at": "2024-06-01 10:00:00"
    },
    {
        "id": 2,
        "first_name": "Bob",
        "last_name": "Smith",
        "email": "bob@company.com",
        "phone": null,
        "department": "HR",
        "position": "HR Manager",
        "salary": 60000.0,
        "is_active": true,
        "created_at": "2024-06-02 09:15:00"
    }
]
```

---

## 3. Get Employee by ID

| Field | Value |
|-------|-------|
| Method | `GET` |
| URL | `http://localhost:8000/api/v1/employees/1` |

Replace `1` with the actual employee ID.

**Success Response — 200 OK:**
```json
{
    "id": 1,
    "first_name": "Alice",
    "last_name": "Johnson",
    "email": "alice@company.com",
    "phone": "9876543210",
    "department": "Engineering",
    "position": "Software Engineer",
    "salary": 75000.0,
    "is_active": true,
    "created_at": "2024-06-01 10:00:00"
}
```

**Error — 404 Not Found:**
```json
{
    "detail": "Employee not found"
}
```

---

## 4. Get Employees by Department

| Field | Value |
|-------|-------|
| Method | `GET` |
| URL | `http://localhost:8000/api/v1/employees/department/Engineering` |

Replace `Engineering` with any department name.

**Success Response — 200 OK:**
```json
[
    {
        "id": 1,
        "first_name": "Alice",
        "last_name": "Johnson",
        "email": "alice@company.com",
        "phone": "9876543210",
        "department": "Engineering",
        "position": "Software Engineer",
        "salary": 75000.0,
        "is_active": true,
        "created_at": "2024-06-01 10:00:00"
    }
]
```

---

## 5. Update Employee

| Field | Value |
|-------|-------|
| Method | `PUT` |
| URL | `http://localhost:8000/api/v1/employees/1` |

Replace `1` with the actual employee ID.

**Headers:**
```
Content-Type: application/json
```

**Request Body (send only fields you want to update):**
```json
{
    "position": "Senior Software Engineer",
    "salary": 95000.00,
    "department": "Engineering"
}
```

> You can send just one field too:
```json
{
    "salary": 90000.00
}
```

**Deactivate an employee:**
```json
{
    "is_active": false
}
```

**Success Response — 200 OK:**
```json
{
    "id": 1,
    "first_name": "Alice",
    "last_name": "Johnson",
    "email": "alice@company.com",
    "phone": "9876543210",
    "department": "Engineering",
    "position": "Senior Software Engineer",
    "salary": 95000.0,
    "is_active": true,
    "created_at": "2024-06-01 10:00:00"
}
```

---

## 6. Delete Employee

| Field | Value |
|-------|-------|
| Method | `DELETE` |
| URL | `http://localhost:8000/api/v1/employees/1` |

Replace `1` with the actual employee ID.

**No body needed.**

**Success Response — 200 OK:**
```json
{
    "message": "Employee 'Alice Johnson' deleted successfully"
}
```

**Error — 404 Not Found:**
```json
{
    "detail": "Employee not found"
}
```

---

## All Endpoints — Quick Reference

### Users
| Method | URL | Description |
|--------|-----|-------------|
| POST | `/api/v1/users` | Create a new user |
| GET | `/api/v1/users` | Get all users |
| GET | `/api/v1/users/{id}` | Get user by ID |
| PUT | `/api/v1/users/{id}` | Update user |
| DELETE | `/api/v1/users/{id}` | Delete user |

### Employees
| Method | URL | Description |
|--------|-----|-------------|
| POST | `/api/v1/employees` | Create a new employee |
| GET | `/api/v1/employees` | Get all employees |
| GET | `/api/v1/employees/{id}` | Get employee by ID |
| GET | `/api/v1/employees/department/{name}` | Get by department |
| PUT | `/api/v1/employees/{id}` | Update employee |
| DELETE | `/api/v1/employees/{id}` | Delete employee |

---

## HTTP Status Codes Used

| Code | Meaning |
|------|---------|
| 200 | OK — request successful |
| 201 | Created — new record added |
| 400 | Bad Request — invalid JSON |
| 404 | Not Found — record does not exist |
| 409 | Conflict — duplicate email |
| 422 | Unprocessable — required field missing |
| 500 | Internal Server Error — DB or server issue |

---

## Postman Setup Guide

1. Open Postman
2. Click **New → Collection** → name it `Employee User API`
3. For every request:
   - Set the correct **Method** (GET / POST / PUT / DELETE)
   - Enter the full **URL**
   - For POST and PUT → go to **Body → raw → JSON** and paste the request body
4. Click **Send**

> Tip: Save each request inside the collection for easy re-use.

---

## Console Logs (what you see in terminal)

Every request prints a trace in your terminal so you can follow the flow:

```
[UserController]  POST /users called
[UserController]  Request body received → {'username': 'john', 'email': 'john@example.com', 'password': 'pass1234'}
[UserService]     create() called with data = {...}
[UserService]     User object ready → User(id=None, username=john, email=john@example.com)
[DB]              run  » INSERT INTO users (username, email, password) VALUES (%s, %s, %s)
[DB]              params » ('john', 'john@example.com', 'pass1234')
[DB]              OK - lastrowid = 1
[DB]              one  » SELECT ... FROM users WHERE id = %s
[UserService]     Row mapped to object → User(id=1, username=john, email=john@example.com)
[UserService]     create() done → User(id=1, ...)
```
