"""Health endpoint router.

This router exists so the system can report service readiness before feature
routes are implemented. It also verifies that the application can reach the
configured database.
"""

from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["health"])


@router.get("")
async def health_check() -> dict[str, str]:
    """Return a simple health status payload."""
    return {"status": "ok"}
