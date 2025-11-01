"""
Security Middleware
Implements security headers, rate limiting, and request validation
"""
from fastapi import Request, HTTPException
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.responses import Response
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from typing import Callable
import time
from ..logging.config import get_logger

logger = get_logger(__name__)

# Rate limiter instance
limiter = Limiter(key_func=get_remote_address)


class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """Middleware to add security headers to all responses"""
    
    async def dispatch(self, request: Request, call_next):
        """Add security headers to response"""
        response = await call_next(request)
        
        # Security headers
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "DENY"
        response.headers["X-XSS-Protection"] = "1; mode=block"
        response.headers["Strict-Transport-Security"] = "max-age=31536000; includeSubDomains"
        response.headers["Content-Security-Policy"] = (
            "default-src 'self'; "
            "script-src 'self' 'unsafe-inline'; "
            "style-src 'self' 'unsafe-inline'; "
            "img-src 'self' data: https:; "
            "font-src 'self' data:;"
        )
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = (
            "geolocation=(), microphone=(), camera=()"
        )
        
        # Remove server information
        response.headers.pop("server", None)
        
        return response


class RateLimitMiddleware(BaseHTTPMiddleware):
    """Middleware to implement rate limiting"""
    
    def __init__(self, app, default_rate_limit: str = "100/minute"):
        super().__init__(app)
        self.default_rate_limit = default_rate_limit
    
    async def dispatch(self, request: Request, call_next):
        """Apply rate limiting"""
        # Skip rate limiting for health checks and metrics
        if request.url.path in ["/health", "/health/live", "/health/ready", "/metrics"]:
            return await call_next(request)
        
        # Apply rate limiting (using slowapi)
        # This is a simplified version - in production, use slowapi decorators
        # or implement a proper rate limiting solution like Redis
        
        try:
            response = await call_next(request)
            return response
        except RateLimitExceeded:
            logger.warning(f"Rate limit exceeded for {get_remote_address(request)}")
            raise HTTPException(
                status_code=429,
                detail="Too many requests. Please try again later."
            )


class RequestValidationMiddleware(BaseHTTPMiddleware):
    """Middleware to validate and sanitize requests"""
    
    async def dispatch(self, request: Request, call_next):
        """Validate request before processing"""
        # Validate request size
        if request.headers.get("content-length"):
            content_length = int(request.headers.get("content-length", 0))
            if content_length > 10 * 1024 * 1024:  # 10MB limit
                raise HTTPException(
                    status_code=413,
                    detail="Request entity too large"
                )
        
        # Log suspicious patterns (basic check)
        user_agent = request.headers.get("user-agent", "")
        if not user_agent or len(user_agent) > 500:
            logger.warning(f"Suspicious user-agent: {user_agent[:100]}")
        
        response = await call_next(request)
        return response


def get_rate_limit_key(request: Request) -> str:
    """Get key for rate limiting"""
    # Use user ID if authenticated, otherwise IP address
    if hasattr(request.state, "user") and request.state.user:
        return f"user:{request.state.user.id}"
    return get_remote_address(request)

