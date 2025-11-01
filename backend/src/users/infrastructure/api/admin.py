"""
Admin API Endpoints for Users
Infrastructure layer - handles HTTP concerns only
Admin-only endpoints for user management
"""
from fastapi import APIRouter, HTTPException, Depends
from typing import List, Optional
from .dtos import UserResponseDTO
from ...application.get_user_profile import GetUserProfile
from ...application.register_user import RegisterUser
from ....shared.middleware.auth_middleware import get_current_admin_user
from ....users.domain.models.user import User
from ....users.domain.interfaces.repositories import IUserRepository
from ....users.infrastructure.db.repositories.user_repository import UserRepository
from ...executions import get_get_user_profile, get_register_user


router = APIRouter(prefix="/api/v1/admin/users", tags=["Admin - Users"])


@router.get("/", response_model=List[UserResponseDTO])
async def admin_get_all_users(
    admin_user: User = Depends(get_current_admin_user),
    user_repo: IUserRepository = Depends(lambda: UserRepository()),
):
    """
    Get all users (Admin only).
    Note: This is a simplified version. In production, add pagination and filters.
    """
    # Note: This would require a get_all method in IUserRepository
    # For now, this is a placeholder that shows the structure
    raise HTTPException(status_code=501, detail="Get all users not yet implemented - requires repository method")


@router.get("/{user_id}", response_model=UserResponseDTO)
async def admin_get_user(
    user_id: int,
    admin_user: User = Depends(get_current_admin_user),
    get_user_profile_use_case: GetUserProfile = Depends(get_get_user_profile),
):
    """
    Get user by ID (Admin only).
    """
    try:
        user = await get_user_profile_use_case.execute(user_id)
        
        return UserResponseDTO(
            id=user.id,
            email=user.email.value,
            first_name=user.first_name,
            last_name=user.last_name,
            role=user.role,
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except LookupError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.post("/", response_model=UserResponseDTO, status_code=201)
async def admin_create_user(
    user_data: dict,  # Should use proper DTO
    admin_user: User = Depends(get_current_admin_user),
    register_user_use_case: RegisterUser = Depends(get_register_user),
):
    """
    Create a new user (Admin only).
    """
    try:
        user = await register_user_use_case.execute(
            email=user_data.get("email"),
            password=user_data.get("password"),
            first_name=user_data.get("first_name"),
            last_name=user_data.get("last_name"),
            role=user_data.get("role", "customer"),
        )
        
        return UserResponseDTO(
            id=user.id,
            email=user.email.value,
            first_name=user.first_name,
            last_name=user.last_name,
            role=user.role,
            is_active=user.is_active,
            created_at=user.created_at,
            updated_at=user.updated_at,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

