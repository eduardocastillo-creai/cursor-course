"""
Input Sanitization
Sanitize user inputs to prevent XSS and injection attacks
"""
import html
import re
from typing import Any, Dict, List, Optional
from ..logging.config import get_logger

logger = get_logger(__name__)


class InputSanitizer:
    """Sanitize user inputs for security"""
    
    # Patterns for potentially dangerous content
    SQL_INJECTION_PATTERNS = [
        r"(\b(SELECT|INSERT|UPDATE|DELETE|DROP|CREATE|ALTER|EXEC|EXECUTE|UNION|SCRIPT)\b)",
        r"(--|#|/\*|\*/|;|\||&)",
        r"(\b(OR|AND)\s+\d+\s*=\s*\d+)",
    ]
    
    XSS_PATTERNS = [
        r"<script[^>]*>.*?</script>",
        r"javascript:",
        r"on\w+\s*=",
        r"<iframe[^>]*>",
        r"<object[^>]*>",
        r"<embed[^>]*>",
    ]
    
    @classmethod
    def sanitize_string(cls, value: str, max_length: Optional[int] = None) -> str:
        """
        Sanitize a string value
        
        Args:
            value: String to sanitize
            max_length: Maximum allowed length
            
        Returns:
            Sanitized string
            
        Raises:
            ValueError: If value contains dangerous patterns
        """
        if not isinstance(value, str):
            value = str(value)
        
        # Check length
        if max_length and len(value) > max_length:
            raise ValueError(f"Input exceeds maximum length of {max_length}")
        
        # Check for SQL injection patterns
        for pattern in cls.SQL_INJECTION_PATTERNS:
            if re.search(pattern, value, re.IGNORECASE):
                logger.warning(f"Potential SQL injection detected: {value[:50]}")
                raise ValueError("Invalid input: potentially dangerous content detected")
        
        # Check for XSS patterns
        for pattern in cls.XSS_PATTERNS:
            if re.search(pattern, value, re.IGNORECASE):
                logger.warning(f"Potential XSS detected: {value[:50]}")
                raise ValueError("Invalid input: potentially dangerous content detected")
        
        # HTML escape
        sanitized = html.escape(value)
        
        # Remove null bytes
        sanitized = sanitized.replace("\x00", "")
        
        # Trim whitespace
        sanitized = sanitized.strip()
        
        return sanitized
    
    @classmethod
    def sanitize_dict(cls, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Sanitize a dictionary recursively
        
        Args:
            data: Dictionary to sanitize
            
        Returns:
            Sanitized dictionary
        """
        sanitized = {}
        
        for key, value in data.items():
            # Sanitize key
            sanitized_key = cls.sanitize_string(key, max_length=100)
            
            # Sanitize value
            if isinstance(value, str):
                sanitized_value = cls.sanitize_string(value)
            elif isinstance(value, dict):
                sanitized_value = cls.sanitize_dict(value)
            elif isinstance(value, list):
                sanitized_value = cls.sanitize_list(value)
            else:
                sanitized_value = value
            
            sanitized[sanitized_key] = sanitized_value
        
        return sanitized
    
    @classmethod
    def sanitize_list(cls, data: List[Any]) -> List[Any]:
        """
        Sanitize a list recursively
        
        Args:
            data: List to sanitize
            
        Returns:
            Sanitized list
        """
        sanitized = []
        
        for item in data:
            if isinstance(item, str):
                sanitized_item = cls.sanitize_string(item)
            elif isinstance(item, dict):
                sanitized_item = cls.sanitize_dict(item)
            elif isinstance(item, list):
                sanitized_item = cls.sanitize_list(item)
            else:
                sanitized_item = item
            
            sanitized.append(sanitized_item)
        
        return sanitized
    
    @classmethod
    def validate_email_format(cls, email: str) -> bool:
        """
        Validate email format (basic validation)
        
        Args:
            email: Email address to validate
            
        Returns:
            True if valid format
        """
        pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
        return bool(re.match(pattern, email))
    
    @classmethod
    def validate_password_strength(cls, password: str) -> tuple[bool, str]:
        """
        Validate password strength
        
        Args:
            password: Password to validate
            
        Returns:
            Tuple of (is_valid, error_message)
        """
        if len(password) < 8:
            return False, "Password must be at least 8 characters"
        
        if not re.search(r"[A-Z]", password):
            return False, "Password must contain at least one uppercase letter"
        
        if not re.search(r"[a-z]", password):
            return False, "Password must contain at least one lowercase letter"
        
        if not re.search(r"\d", password):
            return False, "Password must contain at least one number"
        
        if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
            return False, "Password must contain at least one special character"
        
        return True, ""

