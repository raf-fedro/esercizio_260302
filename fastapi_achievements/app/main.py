"""
Main FastAPI application with automatic documentation
"""
import logging
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import RedirectResponse

from .config import settings
from .database import MongoDB
from .routes import router

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """
    Lifespan context manager for application startup and shutdown
    """
    # Startup
    logger.info("Starting FastAPI application")
    await MongoDB.connect_db(settings.MONGODB_URL, settings.DATABASE_NAME)
    
    yield
    
    # Shutdown
    logger.info("Shutting down FastAPI application")
    await MongoDB.close_db()


# Create FastAPI application with automatic documentation
app = FastAPI(
    title=settings.APP_NAME,
    description=settings.APP_DESCRIPTION,
    version=settings.APP_VERSION,
    lifespan=lifespan,
    docs_url="/api/v1/docs",  # Swagger UI
    redoc_url="/api/v1/redoc",  # ReDoc
    openapi_url="/api/v1/openapi.json",  # OpenAPI schema
    contact={
        "name": "API Support",
        "url": "https://github.com",
        "email": "support@example.com"
    },
    license_info={
        "name": "MIT",
        "url": "https://opensource.org/licenses/MIT",
    },
    servers=[
        {
            "url": "http://localhost:8000",
            "description": "Development server"
        },
        {
            "url": "https://api.example.com",
            "description": "Production server (example)"
        }
    ]
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routes
app.include_router(router)


@app.get("/", tags=["Root"], include_in_schema=False)
async def root():
    """Redirect to API documentation"""
    return RedirectResponse(url="/api/v1/docs")


@app.get("/health", tags=["Health"], name="Health Check", description="Check API health status")
async def health_check():
    """
    Health check endpoint.
    
    Returns the API status.
    """
    return {
        "status": "healthy",
        "service": settings.APP_NAME,
        "version": settings.APP_VERSION
    }


@app.get("/api/v1", tags=["Root"], name="API Info", description="Get API information")
async def api_info():
    """
    Get API information and available endpoints.
    
    Returns metadata about the API.
    """
    return {
        "name": settings.APP_NAME,
        "description": settings.APP_DESCRIPTION,
        "version": settings.APP_VERSION,
        "docs": {
            "swagger": "/api/v1/docs",
            "redoc": "/api/v1/redoc",
            "openapi": "/api/v1/openapi.json"
        },
        "endpoints": {
            "achievements": "/api/v1/achievements",
            "health": "/health"
        }
    }
