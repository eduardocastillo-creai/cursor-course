from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import os
from src.products.infrastructure.api.products import router as products_router
from src.products.infrastructure.api.admin import router as products_admin_router
from src.users.infrastructure.api.auth import router as auth_router
from src.users.infrastructure.api.admin import router as users_admin_router
from src.orders.infrastructure.api.orders import router as orders_router
from src.orders.infrastructure.api.admin import router as orders_admin_router
from src.shared.api.monitoring import router as monitoring_router
from src.shared.middleware.metrics_middleware import MetricsMiddleware
from src.shared.middleware.security_middleware import SecurityHeadersMiddleware, RequestValidationMiddleware
from src.shared.logging.config import setup_logging
from src.shared.database import init_db

# Setup logging
log_level = os.getenv("LOG_LEVEL", "INFO")
setup_logging(log_level=log_level)

# Configure FastAPI application
app = FastAPI(
    title="E-commerce API",
    description="Modern e-commerce API with Clean Architecture",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# CORS configuration
allowed_origins = os.getenv("CORS_ORIGINS", "*").split(",")
app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "PATCH", "DELETE"],
    allow_headers=["*"],
)

# Security middleware (must be first)
app.add_middleware(SecurityHeadersMiddleware)
app.add_middleware(RequestValidationMiddleware)

# Metrics middleware (records HTTP metrics)
app.add_middleware(MetricsMiddleware)

# Include routers
app.include_router(products_router)
app.include_router(auth_router)
app.include_router(orders_router)

# Admin routers (protected by admin middleware)
app.include_router(products_admin_router)
app.include_router(users_admin_router)
app.include_router(orders_admin_router)

# Monitoring routers (health checks, metrics)
app.include_router(monitoring_router)

@app.get("/", tags=["General"])
async def root():
    """Root endpoint - API information"""
    return {
        "message": "E-commerce API",
        "status": "running",
        "version": "1.0.0",
        "docs": "/docs",
        "health": "/health",
        "metrics": "/metrics"
    }

if __name__ == "__main__":
    # Initialize database on startup
    logger = setup_logging.__globals__["get_logger"]("main")
    logger.info("Initializing database...")
    init_db()
    logger.info("Database initialized")
    
    # Get configuration from environment
    host = os.getenv("HOST", "0.0.0.0")
    port = int(os.getenv("PORT", 8000))
    reload = os.getenv("ENVIRONMENT", "development") == "development"
    workers = int(os.getenv("WORKERS", 1))
    
    logger.info(f"Starting E-commerce API on {host}:{port} (reload={reload}, workers={workers})...")
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=reload,
        workers=workers if not reload else 1,  # Workers not compatible with reload
        log_level=log_level.lower(),
    )


