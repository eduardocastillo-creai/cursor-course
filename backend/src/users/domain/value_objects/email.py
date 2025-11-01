"""
Email Value Object
Immutable value object for email addresses with validation
"""
import re
from typing import Optional


class Email:
    """
    Email value object - immutable and validates email format
    
    Rules:
    - Must be valid email format
    - Must be lowercase
    """
    
    # RFC 5322 compliant email regex (simplified)
    EMAIL_REGEX = re.compile(
        r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    )
    
    def __init__(self, value: str):
        """
        Initialize Email value object
        
        Args:
            value: Email address string
            
        Raises:
            ValueError: If email format is invalid
        """
        if not value or not value.strip():
            raise ValueError("Email cannot be empty")
        
        email = value.strip().lower()
        
        if not self.EMAIL_REGEX.match(email):
            raise ValueError(f"Invalid email format: {value}")
        
        self._value = email
    
    @property
    def value(self) -> str:
        """Get email as string"""
        return self._value
    
    def __eq__(self, other) -> bool:
        """Equality comparison by value"""
        if not isinstance(other, Email):
            return False
        return self._value == other._value
    
    def __hash__(self) -> int:
        """Hash for use in sets and dictionaries"""
        return hash(self._value)
    
    def __repr__(self) -> str:
        return f"Email('{self._value}')"
    
    def __str__(self) -> str:
        return self._value

