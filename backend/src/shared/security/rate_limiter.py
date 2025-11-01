"""
Rate Limiting Implementation
Prevents abuse by limiting request rates
"""
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi import Request, HTTPException
from typing import Callable

# Create limiter instance
limiter = Limiter(key_func=get_remote_address)


def rate_limit_exceeded_handler(request: Request, exc: RateLimitExceeded):
    """Handle rate limit exceeded errors"""
    return HTTPException(
        status_code=429,
        detail=f"Rate limit exceeded: {exc.detail}. Please try again later."
    )


# Register error handler
_rate_limit_exceeded_handler = rate_limit_exceeded_handler


# Rate limit decorators
def public_rate_limit(times: int = 100, seconds: int = 60):
    """Rate limit for public endpoints"""
    return limiter.limit(f"{times}/{seconds}second")


def authenticated_rate_limit(times: int = 200, seconds: int = 60):
    """Rate limit for authenticated endpoints"""
    return limiter.limit(f"{times}/{seconds}second")


def admin_rate_limit(times: int = 500, seconds: int = 60):
    """Rate limit for admin endpoints"""
    return limiter.limit(f"{times}/{seconds}second")


def strict_rate_limit(times: int = 10, seconds: int = 60):
    """Strict rate limit for sensitive endpoints (login, register)"""
    return limiter.limit(f"{times}/{seconds}second")

