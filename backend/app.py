"""FastAPI application entrypoint.

This module is the composition root for the backend. It wires logging,
configuration, routers, and exception handling into a single application
instance.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from backend.config import get_settings
from backend.middleware.error_handler import register_exception_handlers
from backend.routers.auth import router as auth_router
from backend.routers.health import router as health_router
from backend.utils.logging import configure_logging


def create_app() -> FastAPI:
    """Create and configure the FastAPI application instance."""
    settings = get_settings()
    configure_logging(settings.log_level)

    app = FastAPI(title=settings.app_name, debug=settings.debug)

    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    app.include_router(health_router)
    app.include_router(auth_router)
    register_exception_handlers(app)

    return app


app = create_app()
