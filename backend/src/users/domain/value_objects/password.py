"""
Password Value Object
Immutable value object for passwords with security rules
"""
import hashlib
import secrets
from typing import Optional


class Password:
    """
    Password value object - immutable and enforces security rules
    
    Rules:
    - Minimum 8 characters
    - Must contain uppercase, lowercase, number, and special character
    - Passwords are hashed (never stored as plain text)
    """
    
    MIN_LENGTH = 8
    
    def __init__(self, plain_password: Optional[str] = None, hashed_password: Optional[str] = None):
        """
        Initialize Password value object
        
        Args:
            plain_password: Plain text password (for new passwords)
            hashed_password: Hashed password (for existing passwords)
            
        Raises:
            ValueError: If password doesn't meet security requirements
        """
        if hashed_password:
            # Loading existing hashed password
            self._hash = hashed_password
        elif plain_password:
            # Creating new password - validate and hash
            self._validate(plain_password)
            self._hash = self._hash_password(plain_password)
        else:
            raise ValueError("Either plain_password or hashed_password must be provided")
    
    @staticmethod
    def _validate(plain_password: str) -> None:
        """
        Validate password meets security requirements
        
        Args:
            plain_password: Plain text password to validate
            
        Raises:
            ValueError: If password doesn't meet requirements
        """
        if not plain_password:
            raise ValueError("Password cannot be empty")
        
        if len(plain_password) < Password.MIN_LENGTH:
            raise ValueError(f"Password must be at least {Password.MIN_LENGTH} characters long")
        
        has_upper = any(c.isupper() for c in plain_password)
        has_lower = any(c.islower() for c in plain_password)
        has_digit = any(c.isdigit() for c in plain_password)
        has_special = any(c in "!@#$%^&*()_+-=[]{}|;:,.<>?" for c in plain_password)
        
        if not has_upper:
            raise ValueError("Password must contain at least one uppercase letter")
        
        if not has_lower:
            raise ValueError("Password must contain at least one lowercase letter")
        
        if not has_digit:
            raise ValueError("Password must contain at least one number")
        
        if not has_special:
            raise ValueError("Password must contain at least one special character")
    
    @staticmethod
    def _hash_password(plain_password: str) -> str:
        """
        Hash password using SHA-256 with salt
        
        Args:
            plain_password: Plain text password
            
        Returns:
            Hashed password string
        """
        # Generate salt
        salt = secrets.token_hex(16)
        
        # Hash password with salt
        password_hash = hashlib.sha256((plain_password + salt).encode()).hexdigest()
        
        # Return salt:hash format for storage
        return f"{salt}:{password_hash}"
    
    def verify(self, plain_password: str) -> bool:
        """
        Verify plain password against hashed password
        
        Args:
            plain_password: Plain text password to verify
            
        Returns:
            True if password matches, False otherwise
        """
        if ':' not in self._hash:
            return False
        
        salt, stored_hash = self._hash.split(':', 1)
        password_hash = hashlib.sha256((plain_password + salt).encode()).hexdigest()
        
        return secrets.compare_digest(password_hash, stored_hash)
    
    @property
    def hashed_value(self) -> str:
        """Get hashed password (for storage)"""
        return self._hash
    
    def __eq__(self, other) -> bool:
        """Equality comparison by hash"""
        if not isinstance(other, Password):
            return False
        return self._hash == other._hash
    
    def __repr__(self) -> str:
        return "Password(hashed=***)"

