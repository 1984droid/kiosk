# app/main.py
import logging
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import JSONResponse

from app.api.v1 import dashboard, service_orders, meta, wip_page, batch_ro, wip, kiosk, part_management, sales_reports, billed_analytics, vehicle_history
from app.core.config import get_api_settings

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Enable DEBUG logging for infrastructure to see query details
logging.getLogger('app.infrastructure').setLevel(logging.DEBUG)

# Add file handler for batch_ro operations
batch_ro_logger = logging.getLogger('app.services.batch_ro_orchestrator')
batch_ro_file_handler = logging.FileHandler('logs/batch_ro.log')
batch_ro_file_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
batch_ro_logger.addHandler(batch_ro_file_handler)
batch_ro_logger.setLevel(logging.DEBUG)

# Add file handler for job manager logs
job_logger = logging.getLogger('app.services.job_manager')
job_file_handler = logging.FileHandler('logs/batch_ro.log')
job_file_handler.setFormatter(logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s'))
job_logger.addHandler(job_file_handler)
job_logger.setLevel(logging.INFO)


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
        version="2.0.0",
        description="""
# Excede Backend API

Production API for Excede service order management, AutoIntegrate sync, kiosk dashboards, and analytics.

## API Categories

* **Meta** - Branch, employee, and status metadata
* **Service Orders** - Service order details and operations
* **Dashboard** - Department dashboards and DWIP
* **Kiosk** - Shop floor dashboards, metrics, and configuration
* **WIP Reports** - Work-in-progress reporting and PDF generation
* **Batch RO** - AutoIntegrate invoice sync and reconciliation
* **Parts Management** - Managed and tape parts search
* **Sales Reports** - Sales analytics by customer and salesman
* **Billed Analytics** - Revenue analytics and goals by branch
* **Vehicle History** - Vehicle service history and cost of ownership analysis
        """,
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_tags=[
            {"name": "System", "description": "Health checks and root endpoints"},
            {"name": "Meta", "description": "Branch, employee, and status metadata"},
            {"name": "Service Orders", "description": "Service order data and operations"},
            {"name": "Dashboard", "description": "Department dashboards and DWIP"},
            {"name": "Kiosk", "description": "Shop floor dashboards, metrics, and configuration"},
            {"name": "WIP Reports", "description": "Work-in-progress reporting and PDF generation"},
            {"name": "Batch RO", "description": "AutoIntegrate invoice sync and reconciliation"},
            {"name": "Parts", "description": "Parts management and search"},
            {"name": "Sales Reports", "description": "Sales analytics by customer and salesman"},
            {"name": "Billed Analytics", "description": "Revenue analytics and goals by branch"},
            {"name": "Vehicle History", "description": "Vehicle service history and cost of ownership analysis"},
        ],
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
    @app.get("/health", tags=["System"])
    async def health_check():
        """Health check endpoint for load balancers"""
        return {"status": "healthy", "service": "excede-backend"}

    @app.get("/", tags=["System"])
    async def root():
        """Root endpoint - API information and documentation links"""
        return {
            "service": "Excede Backend API",
            "version": "2.0.0",
            "docs": "/docs",
            "redoc": "/redoc",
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

    # ========================================================================
    # API v1 Routers - Organized by category
    # ========================================================================

    # Meta - Branch, employee, and status metadata
    app.include_router(
        meta.router,
        prefix="/api/v1",
        tags=["Meta"],
    )

    # Service Orders - Service order details and operations
    app.include_router(
        service_orders.router,
        prefix="/api/v1/service-orders",
        tags=["Service Orders"],
    )

    # Dashboard - Department dashboards and DWIP
    app.include_router(
        dashboard.router,
        prefix="/api/v1/dashboard",
        tags=["Dashboard"],
    )

    # Kiosk - Shop floor dashboards, metrics, and configuration
    app.include_router(
        kiosk.router,
        prefix="/api/v1/kiosk",
        tags=["Kiosk"],
    )

    # WIP Reports - Work-in-progress reporting and PDF generation
    app.include_router(
        wip.router,
        prefix="/api/v1/wip",
        tags=["WIP Reports"],
    )

    # Batch RO - AutoIntegrate invoice sync and reconciliation
    app.include_router(
        batch_ro.router,
        prefix="/api/v1/batch-ro",
        tags=["Batch RO"],
    )

    # Parts - Parts management and search
    app.include_router(
        part_management.router,
        prefix="/api/v1",
        tags=["Parts"],
    )

    # Sales Reports - Sales analytics by customer and salesman
    app.include_router(
        sales_reports.router,
        prefix="/api/v1",
        tags=["Sales Reports"],
    )

    # Billed Analytics - Revenue analytics and goals by branch
    app.include_router(
        billed_analytics.router,
        prefix="/api/v1",
        tags=["Billed Analytics"],
    )

    # Vehicle History - Vehicle service history and cost of ownership
    app.include_router(
        vehicle_history.router,
        prefix="/api/v1",
        tags=["Vehicle History"],
    )

    # WIP page router (deprecated HTML UI)
    app.include_router(
        wip_page.router,
        tags=["Deprecated UI"],
    )

    return app


app = create_app()
