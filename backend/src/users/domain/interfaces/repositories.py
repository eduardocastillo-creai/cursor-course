"""
User Repository Interface
Defines the contract for user data access (abstraction)
"""
from abc import ABC, abstractmethod
from typing import Optional
from ..models.user import User
from ..value_objects.email import Email


class IUserRepository(ABC):
    """
    User repository interface
    
    Defines the contract for user data access operations.
    Implementation is in infrastructure layer.
    """
    
    @abstractmethod
    async def create(self, user: User) -> User:
        """
        Create a new user
        
        Args:
            user: User domain entity (without ID)
            
        Returns:
            Created user with assigned ID
        """
        pass
    
    @abstractmethod
    async def get_by_id(self, user_id: int) -> Optional[User]:
        """
        Get user by ID
        
        Args:
            user_id: User ID
            
        Returns:
            User if found, None otherwise
        """
        pass
    
    @abstractmethod
    async def get_by_email(self, email: Email) -> Optional[User]:
        """
        Get user by email
        
        Args:
            email: Email value object
            
        Returns:
            User if found, None otherwise
        """
        pass
    
    @abstractmethod
    async def update(self, user: User) -> User:
        """
        Update existing user
        
        Args:
            user: User domain entity with updated values
            
        Returns:
            Updated user
        """
        pass
    
    @abstractmethod
    async def exists(self, email: Email) -> bool:
        """
        Check if user exists with given email
        
        Args:
            email: Email value object to check
            
        Returns:
            True if exists, False otherwise
        """
        pass

