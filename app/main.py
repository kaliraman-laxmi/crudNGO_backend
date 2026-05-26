# main.py
# This is the starting point of the application
# We create the FastAPI app and register our routes here

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.controllers.user_controller        import router as user_router
from app.controllers.employee_controller    import router as employee_router
from app.controllers.donation_controller    import router as donation_router
from app.controllers.event_controller       import router as event_router
from app.controllers.participant_controller import router as participant_router
from app.controllers.member_controller import router as member_router
from app.controllers.volunteer_controller import router as volunteer_router
from app.controllers.receipt_controller import router as receipt_router

app = FastAPI(title="Employee, User, Donation, Event & Participant API", version="1.0.0")

# ── CORS ──────────────────────────────────────────────────────────────────────
# This allows your frontend (VS Code Live Server) to call this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        "http://localhost:5501",
        "http://127.0.0.1:5501",   # ← your actual Live Server port
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Register routes ───────────────────────────────────────────────────────────
app.include_router(user_router,         prefix="/api/v1")
app.include_router(employee_router,     prefix="/api/v1")
app.include_router(donation_router,     prefix="/api/v1")
app.include_router(event_router,        prefix="/api/v1")
app.include_router(participant_router,  prefix="/api/v1")
app.include_router(member_router, prefix="/api/v1")
app.include_router(volunteer_router, prefix="/api/v1")
app.include_router(receipt_router, prefix="/api/v1")
print("[App] Server started")
print("[App] Users       → /api/v1/users")
print("[App] Employees   → /api/v1/employees")
print("[App] Donations   → /api/v1/donations")
print("[App] Events      → /api/v1/events")
print("[App] Participant → /api/v1/participants")
print("[App] Members     → /api/v1/members")
print("[App] Volunteers  → /api/v1/volunteers")
@app.get("/")
def health():
    return {"status": "ok", "message": "API is running"}
