"""
Authentication API Endpoints
Infrastructure layer - handles HTTP concerns only
"""
from fastapi import APIRouter, HTTPException, Depends, Request
from typing import Optional
from .dtos import RegisterDTO, LoginDTO, RefreshTokenDTO, AuthResponseDTO, UserResponseDTO
from ...application.register_user import RegisterUser
from ...application.login_user import LoginUser
from ...application.get_user_profile import GetUserProfile
from ...infrastructure.auth.jwt_service import JWTService
from ...shared.middleware.auth_middleware import get_current_user
from ...shared.security.input_sanitizer import InputSanitizer
from ...executions import (
    get_register_user,
    get_login_user,
    get_get_user_profile,
)
from ...domain.models.user import User


router = APIRouter(prefix="/api/v1/auth", tags=["Authentication"])


# JWT Service instance
jwt_service = JWTService()


# Rate limiting decorator (informational - actual limiting handled by middleware)
def strict_rate_limit(times: int = 10, seconds: int = 60):
    """Placeholder decorator for rate limiting"""
    def decorator(func):
        func._rate_limit = {"times": times, "seconds": seconds}
        return func
    return decorator


@router.post("/register", response_model=AuthResponseDTO, status_code=201)
@strict_rate_limit(times=5, seconds=60)  # Limit to 5 registrations per minute per IP
async def register(
    request: Request,
    register_data: RegisterDTO,
    register_user_use_case: RegisterUser = Depends(get_register_user),
):
    """
    Register a new user.
    
    This endpoint handles HTTP concerns only.
    Business logic is in the use case.
    
    Rate limited: 5 requests per minute per IP
    """
    try:
        # Sanitize inputs
        sanitizer = InputSanitizer()
        email = sanitizer.sanitize_string(register_data.email, max_length=255)
        first_name = sanitizer.sanitize_string(register_data.first_name, max_length=100)
        last_name = sanitizer.sanitize_string(register_data.last_name, max_length=100)
        
        # Validate email format
        if not sanitizer.validate_email_format(email):
            raise HTTPException(status_code=400, detail="Invalid email format")
        
        # Validate password strength
        is_valid, error_msg = sanitizer.validate_password_strength(register_data.password)
        if not is_valid:
            raise HTTPException(status_code=400, detail=error_msg)
        
        user = await register_user_use_case.execute(
            email=email,
            password=register_data.password,
            first_name=first_name,
            last_name=last_name,
        )
        
        # Generate tokens
        access_token = jwt_service.create_access_token(user)
        refresh_token = jwt_service.create_refresh_token(user)
        
        return AuthResponseDTO(
            access_token=access_token,
            refresh_token=refresh_token,
            user=UserResponseDTO(
                id=user.id,
                email=user.email.value,
                first_name=user.first_name,
                last_name=user.last_name,
                role=user.role,
                is_active=user.is_active,
                created_at=user.created_at,
                updated_at=user.updated_at,
            ),
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/login", response_model=AuthResponseDTO)
@strict_rate_limit(times=10, seconds=60)  # Limit to 10 login attempts per minute per IP
async def login(
    request: Request,
    login_data: LoginDTO,
    login_user_use_case: LoginUser = Depends(get_login_user),
):
    """
    Login user and return JWT tokens.
    
    This endpoint handles HTTP concerns only.
    Business logic is in the use case.
    
    Rate limited: 10 requests per minute per IP
    """
    try:
        # Sanitize email input
        sanitizer = InputSanitizer()
        email = sanitizer.sanitize_string(login_data.email, max_length=255)
        
        if not sanitizer.validate_email_format(email):
            raise HTTPException(status_code=400, detail="Invalid email format")
        
        user = await login_user_use_case.execute(
            email=email,
            password=login_data.password,
        )
        
        # Generate tokens
        access_token = jwt_service.create_access_token(user)
        refresh_token = jwt_service.create_refresh_token(user)
        
        return AuthResponseDTO(
            access_token=access_token,
            refresh_token=refresh_token,
            user=UserResponseDTO(
                id=user.id,
                email=user.email.value,
                first_name=user.first_name,
                last_name=user.last_name,
                role=user.role,
                is_active=user.is_active,
                created_at=user.created_at,
                updated_at=user.updated_at,
            ),
        )
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
    except PermissionError as e:
        raise HTTPException(status_code=403, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/refresh", response_model=AuthResponseDTO)
async def refresh_token(
    refresh_data: RefreshTokenDTO,
    get_user_profile_use_case: GetUserProfile = Depends(get_get_user_profile),
):
    """
    Refresh access token using refresh token.
    """
    try:
        payload = jwt_service.verify_token(refresh_data.refresh_token)
        if not payload or payload.get("type") != "refresh":
            raise HTTPException(status_code=401, detail="Invalid or expired refresh token")
        
        user_id = int(payload.get("sub", 0))
        if not user_id:
            raise HTTPException(status_code=401, detail="Invalid refresh token")
        
        # Fetch user to generate new tokens
        user = await get_user_profile_use_case.execute(user_id)
        
        # Generate new tokens
        new_access_token = jwt_service.create_access_token(user)
        new_refresh_token = jwt_service.create_refresh_token(user)
        
        return AuthResponseDTO(
            access_token=new_access_token,
            refresh_token=new_refresh_token,
            user=UserResponseDTO(
                id=user.id,
                email=user.email.value,
                first_name=user.first_name,
                last_name=user.last_name,
                role=user.role,
                is_active=user.is_active,
                created_at=user.created_at,
                updated_at=user.updated_at,
            ),
        )
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
    except LookupError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/me", response_model=UserResponseDTO)
async def get_current_user_profile(
    current_user: User = Depends(get_current_user),
):
    """
    Get current authenticated user profile.
    
    Requires authentication via Bearer token.
    """
    return UserResponseDTO(
        id=current_user.id,
        email=current_user.email.value,
        first_name=current_user.first_name,
        last_name=current_user.last_name,
        role=current_user.role,
        is_active=current_user.is_active,
        created_at=current_user.created_at,
        updated_at=current_user.updated_at,
    )

