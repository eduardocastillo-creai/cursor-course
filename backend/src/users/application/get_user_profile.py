"""
Get User Profile Use Case
Application layer - orchestrates domain entities and repositories
"""
from typing import Optional
from ...domain.interfaces.repositories import IUserRepository
from ...domain.models.user import User


class GetUserProfile:
    """
    Use case for getting user profile by ID
    """
    
    def __init__(self, user_repository: IUserRepository):
        """
        Initialize GetUserProfile use case
        
        Args:
            user_repository: User repository (injected via DI)
        """
        self._user_repository = user_repository
    
    async def execute(self, user_id: int) -> User:
        """
        Execute get user profile use case
        
        Args:
            user_id: User ID
            
        Returns:
            User domain entity
            
        Raises:
            ValueError: If user_id is invalid
            LookupError: If user not found
        """
        if user_id <= 0:
            raise ValueError("User ID must be greater than 0")
        
        user = await self._user_repository.get_by_id(user_id)
        
        if not user:
            raise LookupError(f"User with ID {user_id} not found")
        
        return user

