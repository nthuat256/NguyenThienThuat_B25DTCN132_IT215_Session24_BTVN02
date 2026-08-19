from enum import Enum
from typing import Callable

from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware


class UserRole(str, Enum):
    DISPATCHER = "DISPATCHER"
    DRIVER = "DRIVER"
    CUSTOMER_SUPPORT = "CUSTOMER_SUPPORT"


ROUTE_PERMISSIONS: dict[tuple[str, str], set[UserRole]] = {
    ("POST", "/api/v1/orders/assign"): {UserRole.DISPATCHER},
    ("PATCH", "/api/v1/orders/status"): {UserRole.DISPATCHER, UserRole.DRIVER},
    ("GET", "/api/v1/orders/track"): {
        UserRole.DISPATCHER,
        UserRole.DRIVER,
        UserRole.CUSTOMER_SUPPORT,
    },
}


class RBACMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, permissions: dict = ROUTE_PERMISSIONS):
        super().__init__(app)
        self.permissions = permissions

    async def dispatch(self, request: Request, call_next: Callable):
        key = (request.method.upper(), request.url.path)
        required_roles = self.permissions.get(key)

        if required_roles is not None:
            raw_role = request.headers.get("X-Role-Identity")
            try:
                user_role = UserRole(raw_role)
            except ValueError:
                return JSONResponse(
                    status_code=403,
                    content={
                        "status": "Rejected",
                        "reason": "Unauthorized action for this role",
                    },
                )

            if user_role not in required_roles:
                return JSONResponse(
                    status_code=403,
                    content={
                        "status": "Rejected",
                        "reason": "Unauthorized action for this role",
                    },
                )

        return await call_next(request)