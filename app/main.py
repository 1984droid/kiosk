# app/main.py
import logging
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import JSONResponse

from app.api.v1 import dashboard, service_orders, meta, wip_page, batch_ro, wip, kiosk, part_management, sales_reports, billed_analytics
from app.core.config import get_api_settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Enable DEBUG logging for infrastructure to see query details
logging.getLogger('app.infrastructure').setLevel(logging.DEBUG)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan events for startup and shutdown"""
    # Startup
    logger.info("Starting Excede Backend API...")
    settings = get_api_settings()
    logger.info(f"API running with CORS origins: {settings.cors_origins}")
    yield
    # Shutdown
    logger.info("Shutting down Excede Backend API...")


def create_app() -> FastAPI:
    """Create and configure the FastAPI application"""
    settings = get_api_settings()

    app = FastAPI(
        title="Excede Backend API",
        version="0.1.0",
        description="Production API for Excede service order management",
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
    )

    # CORS Middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # GZip compression for responses
    app.add_middleware(GZipMiddleware, minimum_size=1000)

    # Request timing middleware
    @app.middleware("http")
    async def add_process_time_header(request: Request, call_next):
        start_time = time.time()
        response = await call_next(request)
        process_time = time.time() - start_time
        response.headers["X-Process-Time"] = str(process_time)
        return response

    # Health check endpoint
    @app.get("/health", tags=["monitoring"])
    async def health_check():
        """Health check endpoint for load balancers"""
        return {"status": "healthy", "service": "excede-backend"}

    @app.get("/", tags=["root"])
    async def root():
        """Root endpoint"""
        return {
            "service": "Excede Backend API",
            "version": "0.1.0",
            "docs": "/docs",
            "health": "/health"
        }

    # Exception handler
    @app.exception_handler(Exception)
    async def global_exception_handler(request: Request, exc: Exception):
        logger.error(f"Global exception: {exc}", exc_info=True)
        return JSONResponse(
            status_code=500,
            content={"detail": "Internal server error"}
        )

    # v1 API routers
    app.include_router(
        meta.router,
        prefix="/api/v1",
        tags=["meta"],
    )

    app.include_router(
        dashboard.router,
        prefix="/api/v1/dashboard",
        tags=["dashboard"],
    )

    app.include_router(
        service_orders.router,
        prefix="/api/v1/service-orders",
        tags=["service-orders"],
    )

    app.include_router(
        batch_ro.router,
        prefix="/api/v1/batch-ro",
        tags=["batch-ro"],
    )

    app.include_router(
        wip.router,
        prefix="/api/v1/wip",
        tags=["wip"],
    )

    app.include_router(
        kiosk.router,
        prefix="/api/v1/kiosk",
        tags=["kiosk"],
    )

    app.include_router(
        part_management.router,
        prefix="/api/v1",
        tags=["parts"],
    )

    app.include_router(
        sales_reports.router,
        prefix="/api/v1",
        tags=["sales-reports"],
    )

    app.include_router(
        billed_analytics.router,
        prefix="/api/v1",
        tags=["billed-analytics"],
    )

    # WIP page router (UI)
    app.include_router(wip_page.router, tags=["ui"])

    return app


app = create_app()
