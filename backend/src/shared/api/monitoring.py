"""
Monitoring API Endpoints
Health checks, metrics, and observability endpoints
"""
from fastapi import APIRouter
from ..health.health_check import HealthCheckService
from ..metrics.prometheus import get_metrics_response

router = APIRouter(tags=["Monitoring"])

# Health check service instance
health_service = HealthCheckService()


@router.get("/health")
async def health():
    """
    Comprehensive health check endpoint.
    Returns detailed status of all system components.
    """
    return health_service.perform_all_checks()


@router.get("/health/live")
async def liveness():
    """
    Kubernetes liveness probe.
    Simple check if the application is running.
    """
    return health_service.get_liveness()


@router.get("/health/ready")
async def readiness():
    """
    Kubernetes readiness probe.
    Checks if the application is ready to serve traffic.
    """
    return health_service.get_readiness()


@router.get("/metrics")
async def metrics():
    """
    Prometheus metrics endpoint.
    Returns metrics in Prometheus format.
    """
    return get_metrics_response()

