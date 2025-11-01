"""
Register User Use Case
Application layer - orchestrates domain entities and repositories
"""
from ...domain.interfaces.repositories import IUserRepository
from ...domain.models.user import User
from ...domain.value_objects.email import Email
from ...domain.value_objects.password import Password


class RegisterUser:
    """
    Use case for registering a new user
    
    This is part of the Application layer (use cases).
    It depends only on domain abstractions (repository interface).
    """
    
    def __init__(self, user_repository: IUserRepository):
        """
        Initialize RegisterUser use case
        
        Args:
            user_repository: User repository (injected via DI)
        """
        self._user_repository = user_repository
    
    async def execute(
        self,
        email: str,
        password: str,
        first_name: str,
        last_name: str,
        role: str = "customer",
    ) -> User:
        """
        Execute register user use case
        
        Args:
            email: User email address
            password: Plain text password
            first_name: User's first name
            last_name: User's last name
            role: User role (default: customer)
            
        Returns:
            Created User domain entity
            
        Raises:
            ValueError: If validation fails or user already exists
        """
        # Create value objects (they validate themselves)
        try:
            email_vo = Email(email)
            password_vo = Password(plain_password=password)
        except ValueError as e:
            raise ValueError(f"Invalid user data: {e}")
        
        # Check if user already exists
        existing_user = await self._user_repository.get_by_email(email_vo)
        if existing_user:
            raise ValueError(f"User with email {email} already exists")
        
        # Validate names
        if not first_name or not first_name.strip():
            raise ValueError("First name is required")
        
        if not last_name or not last_name.strip():
            raise ValueError("Last name is required")
        
        # Validate role
        if role not in ["customer", "admin"]:
            raise ValueError(f"Invalid role: {role}. Must be 'customer' or 'admin'")
        
        # Create domain entity
        user = User(
            id=None,  # Will be assigned by repository
            email=email_vo,
            password=password_vo,
            first_name=first_name.strip(),
            last_name=last_name.strip(),
            role=role,
            is_active=True,
        )
        
        # Use repository (interface, not implementation)
        created_user = await self._user_repository.create(user)
        
        # Record business metric
        from ....shared.metrics.prometheus import MetricsCollector
        MetricsCollector.record_user_registered()
        
        return created_user

