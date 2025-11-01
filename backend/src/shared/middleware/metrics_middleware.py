"""
Metrics Middleware
Records HTTP request metrics for Prometheus
"""
from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import StreamingResponse
import time
from ..metrics.prometheus import MetricsCollector


class MetricsMiddleware(BaseHTTPMiddleware):
    """Middleware to collect HTTP metrics"""
    
    async def dispatch(self, request: Request, call_next):
        """Process request and record metrics"""
        start_time = time.time()
        
        # Get endpoint path (normalize for metrics)
        endpoint = request.url.path
        # Replace path parameters with placeholders
        if request.url.path.startswith("/api/v1/products/") and len(request.url.path.split("/")) > 4:
            endpoint = "/api/v1/products/{id}"
        elif request.url.path.startswith("/api/v1/orders/") and len(request.url.path.split("/")) > 4:
            endpoint = "/api/v1/orders/{id}"
        elif request.url.path.startswith("/api/v1/users/") and len(request.url.path.split("/")) > 4:
            endpoint = "/api/v1/users/{id}"
        
        # Process request
        response = await call_next(request)
        
        # Calculate duration
        duration = time.time() - start_time
        
        # Record metrics (only for non-streaming responses)
        if isinstance(response, StreamingResponse):
            # For streaming responses, we might need to handle differently
            # For now, we'll record after the response is complete
            pass
        else:
            # Record metrics
            MetricsCollector.record_http_request(
                method=request.method,
                endpoint=endpoint,
                status_code=response.status_code,
                duration=duration
            )
        
        return response

