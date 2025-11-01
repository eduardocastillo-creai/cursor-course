"""
Login User Use Case
Application layer - orchestrates domain entities and repositories
"""
from typing import Optional
from ...domain.interfaces.repositories import IUserRepository
from ...domain.models.user import User
from ...domain.value_objects.email import Email


class LoginUser:
    """
    Use case for user authentication
    
    This is part of the Application layer (use cases).
    It depends only on domain abstractions (repository interface).
    """
    
    def __init__(self, user_repository: IUserRepository):
        """
        Initialize LoginUser use case
        
        Args:
            user_repository: User repository (injected via DI)
        """
        self._user_repository = user_repository
    
    async def execute(self, email: str, password: str) -> User:
        """
        Execute login use case
        
        Args:
            email: User email address
            password: Plain text password
            
        Returns:
            Authenticated User domain entity
            
        Raises:
            ValueError: If email or password is invalid
            PermissionError: If user is inactive
        """
        # Create email value object (validates format)
        try:
            email_vo = Email(email)
        except ValueError as e:
            raise ValueError(f"Invalid email format: {e}")
        
        # Get user by email
        user = await self._user_repository.get_by_email(email_vo)
        if not user:
            raise ValueError("Invalid email or password")
        
        # Verify password
        if not user.verify_password(password):
            raise ValueError("Invalid email or password")
        
        # Check if user is active
        if not user.is_active:
            raise PermissionError("User account is inactive")
        
        return user

