"""
User Domain Entity
Rich domain model with business logic and behavior
"""
from typing import Optional
from datetime import datetime
from ..value_objects.email import Email
from ..value_objects.password import Password


class User:
    """
    User domain entity with business logic
    
    This is NOT a Pydantic model - it's a domain entity with behavior.
    DTOs (Pydantic models) are used for API boundaries.
    """
    
    def __init__(
        self,
        id: Optional[int],
        email: Email,
        password: Password,
        first_name: str,
        last_name: str,
        role: str = "customer",
        is_active: bool = True,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        """
        Initialize User domain entity
        
        Args:
            id: User ID (None for new users)
            email: Email value object
            password: Password value object (hashed)
            first_name: User's first name
            last_name: User's last name
            role: User role (customer or admin)
            is_active: Whether user is active
            created_at: Creation timestamp
            updated_at: Last update timestamp
        """
        if not first_name or not first_name.strip():
            raise ValueError("First name is required and cannot be empty")
        
        if not last_name or not last_name.strip():
            raise ValueError("Last name is required and cannot be empty")
        
        if role not in ["customer", "admin"]:
            raise ValueError(f"Invalid role: {role}. Must be 'customer' or 'admin'")
        
        self._id = id
        self._email = email
        self._password = password
        self._first_name = first_name.strip()
        self._last_name = last_name.strip()
        self._role = role
        self._is_active = is_active
        self._created_at = created_at or datetime.utcnow()
        self._updated_at = updated_at or datetime.utcnow()
    
    @property
    def id(self) -> Optional[int]:
        """Get user ID"""
        return self._id
    
    @property
    def email(self) -> Email:
        """Get user email (value object)"""
        return self._email
    
    @property
    def password(self) -> Password:
        """Get user password (value object, hashed)"""
        return self._password
    
    @property
    def first_name(self) -> str:
        """Get user's first name"""
        return self._first_name
    
    @property
    def last_name(self) -> str:
        """Get user's full name"""
        return self._last_name
    
    @property
    def full_name(self) -> str:
        """Get user's full name"""
        return f"{self._first_name} {self._last_name}"
    
    @property
    def role(self) -> str:
        """Get user role"""
        return self._role
    
    @property
    def is_active(self) -> bool:
        """Check if user is active"""
        return self._is_active
    
    @property
    def is_admin(self) -> bool:
        """Check if user is admin"""
        return self._role == "admin"
    
    @property
    def created_at(self) -> datetime:
        """Get creation timestamp"""
        return self._created_at
    
    @property
    def updated_at(self) -> datetime:
        """Get last update timestamp"""
        return self._updated_at
    
    def verify_password(self, plain_password: str) -> bool:
        """
        Verify password against stored hash
        
        Args:
            plain_password: Plain text password to verify
            
        Returns:
            True if password matches, False otherwise
        """
        return self._password.verify(plain_password)
    
    def change_password(self, old_password: str, new_password: str) -> None:
        """
        Change user password
        
        Args:
            old_password: Current password
            new_password: New password
            
        Raises:
            ValueError: If old password is incorrect or new password is invalid
        """
        if not self.verify_password(old_password):
            raise ValueError("Current password is incorrect")
        
        self._password = Password(plain_password=new_password)
        self._touch()
    
    def deactivate(self) -> None:
        """Deactivate user account"""
        self._is_active = False
        self._touch()
    
    def activate(self) -> None:
        """Activate user account"""
        self._is_active = True
        self._touch()
    
    def promote_to_admin(self) -> None:
        """Promote user to admin role"""
        self._role = "admin"
        self._touch()
    
    def demote_to_customer(self) -> None:
        """Demote user to customer role"""
        self._role = "customer"
        self._touch()
    
    def _touch(self) -> None:
        """Update the updated_at timestamp"""
        self._updated_at = datetime.utcnow()
    
    def __eq__(self, other) -> bool:
        """Equality comparison by ID"""
        if not isinstance(other, User):
            return False
        return self._id is not None and self._id == other._id
    
    def __repr__(self) -> str:
        return f"User(id={self._id}, email={self._email}, role={self._role})"

