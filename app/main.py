# main.py
# This is the starting point of the application
# We create the FastAPI app and register our routes here

from fastapi import FastAPI
from app.controllers.user_controller     import router as user_router
from app.controllers.employee_controller import router as employee_router
from app.controllers.donation_controller import router as donation_router
from app.controllers.event_controller    import router as event_router
from app.controllers.participant_controller    import router as participant_router

app = FastAPI(title="Employee, User, Donation, Event & Participant API", version="1.0.0")

# Register routes
app.include_router(user_router,         prefix="/api/v1")
app.include_router(employee_router,     prefix="/api/v1")
app.include_router(donation_router,     prefix="/api/v1")
app.include_router(event_router,        prefix="/api/v1")
app.include_router(participant_router,  prefix="/api/v1")

print("[App] Server started")
print("[App] Users       → /api/v1/users")
print("[App] Employees   → /api/v1/employees")
print("[App] Donations   → /api/v1/donations")
print("[App] Events      → /api/v1/events")
print("[App] Participant → /api/v1/participants")

@app.get("/")
def health():
    return {"status": "ok", "message": "API is running"}
