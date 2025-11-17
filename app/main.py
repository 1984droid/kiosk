# app/main.py
import logging
from fastapi import FastAPI

from app.api.v1 import dashboard, calendar, service_orders, meta

# Enable debug logging
logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)

def create_app() -> FastAPI:
    app = FastAPI(
        title="Excede Backend API",
        version="0.1.0",
    )

    # v1 routers
    app.include_router(
        meta.router,
        prefix="/api/v1",
    )

    app.include_router(
        dashboard.router,
        prefix="/api/v1/dashboard",
        tags=["dashboard"],
    )
    app.include_router(
        calendar.router,
        prefix="/api/v1/calendar",
        tags=["calendar"],
    )
    app.include_router(
        service_orders.router,
        prefix="/api/v1/service-orders",
        tags=["service-orders"],
    )

    return app


app = create_app()
