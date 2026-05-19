# utils/api_response.py
#
# This class wraps every API response in a standard format.
# Every endpoint returns the same structure so frontend always knows what to expect.
#
# SUCCESS response looks like:
# {
#     "success": true,
#     "message": "User created successfully",
#     "data": { ...user object... }
# }
#
# ERROR response looks like:
# {
#     "success": false,
#     "message": "User not found",
#     "data": null
# }

from fastapi.responses import JSONResponse


class ApiResponse:

    # ── Success response ──────────────────────────────────────────────────────
    @staticmethod
    def success(data=None, message="Request successful", status_code=200):
        print(f"[ApiResponse] success | status={status_code} | message='{message}'")
        return JSONResponse(
            status_code=status_code,
            content={
                "success": True,
                "message": message,
                "data":    data
            }
        )

    # ── Created response (for POST) ───────────────────────────────────────────
    @staticmethod
    def created(data=None, message="Record created successfully"):
        print(f"[ApiResponse] created | message='{message}'")
        return JSONResponse(
            status_code=201,
            content={
                "success": True,
                "message": message,
                "data":    data
            }
        )

    # ── Error response ────────────────────────────────────────────────────────
    @staticmethod
    def error(message="Something went wrong", status_code=400, data=None):
        print(f"[ApiResponse] error | status={status_code} | message='{message}'")
        return JSONResponse(
            status_code=status_code,
            content={
                "success": False,
                "message": message,
                "data":    data
            }
        )

    # ── Not found response ────────────────────────────────────────────────────
    @staticmethod
    def not_found(message="Record not found"):
        print(f"[ApiResponse] not_found | message='{message}'")
        return JSONResponse(
            status_code=404,
            content={
                "success": False,
                "message": message,
                "data":    None
            }
        )

    # ── Validation error response ─────────────────────────────────────────────
    @staticmethod
    def validation_error(message="Validation failed"):
        print(f"[ApiResponse] validation_error | message='{message}'")
        return JSONResponse(
            status_code=422,
            content={
                "success": False,
                "message": message,
                "data":    None
            }
        )

    # ── Conflict response (duplicate email etc.) ──────────────────────────────
    @staticmethod
    def conflict(message="Record already exists"):
        print(f"[ApiResponse] conflict | message='{message}'")
        return JSONResponse(
            status_code=409,
            content={
                "success": False,
                "message": message,
                "data":    None
            }
        )
