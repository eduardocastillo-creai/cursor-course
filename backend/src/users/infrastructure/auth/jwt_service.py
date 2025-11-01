"""
JWT Authentication Service
Infrastructure layer - handles JWT token generation and validation
"""
import jwt
import os
from datetime import datetime, timedelta
from typing import Optional, Dict, Any
from ...domain.models.user import User


class JWTService:
    """
    Service for JWT token operations
    
    Handles token generation, validation, and payload extraction.
    """
    
    def __init__(self, secret_key: Optional[str] = None, algorithm: str = "HS256"):
        """
        Initialize JWT Service
        
        Args:
            secret_key: JWT secret key (from env or default)
            algorithm: JWT algorithm (default: HS256)
        """
        self._secret_key = secret_key or os.getenv("JWT_SECRET_KEY", "super-secret-key-change-in-production")
        self._algorithm = algorithm
    
    def create_access_token(self, user: User, expires_minutes: int = 30) -> str:
        """
        Create JWT access token for user
        
        Args:
            user: User domain entity
            expires_minutes: Token expiration time in minutes
            
        Returns:
            JWT token string
        """
        if user.id is None:
            raise ValueError("Cannot create token for user without ID")
        
        payload: Dict[str, Any] = {
            "sub": str(user.id),  # Subject (user ID)
            "email": user.email.value,
            "role": user.role,
            "exp": datetime.utcnow() + timedelta(minutes=expires_minutes),
            "iat": datetime.utcnow(),
        }
        
        return jwt.encode(payload, self._secret_key, algorithm=self._algorithm)
    
    def create_refresh_token(self, user: User, expires_days: int = 7) -> str:
        """
        Create JWT refresh token for user
        
        Args:
            user: User domain entity
            expires_days: Token expiration time in days
            
        Returns:
            JWT refresh token string
        """
        if user.id is None:
            raise ValueError("Cannot create token for user without ID")
        
        payload: Dict[str, Any] = {
            "sub": str(user.id),
            "type": "refresh",
            "exp": datetime.utcnow() + timedelta(days=expires_days),
            "iat": datetime.utcnow(),
        }
        
        return jwt.encode(payload, self._secret_key, algorithm=self._algorithm)
    
    def verify_token(self, token: str) -> Optional[Dict[str, Any]]:
        """
        Verify and decode JWT token
        
        Args:
            token: JWT token string
            
        Returns:
            Decoded token payload if valid, None otherwise
        """
        try:
            payload = jwt.decode(token, self._secret_key, algorithms=[self._algorithm])
            return payload
        except jwt.ExpiredSignatureError:
            return None
        except jwt.InvalidTokenError:
            return None
    
    def get_user_id_from_token(self, token: str) -> Optional[int]:
        """
        Extract user ID from token
        
        Args:
            token: JWT token string
            
        Returns:
            User ID if token is valid, None otherwise
        """
        payload = self.verify_token(token)
        if payload and "sub" in payload:
            try:
                return int(payload["sub"])
            except (ValueError, TypeError):
                return None
        return None
    
    def refresh_access_token(self, refresh_token: str) -> Optional[str]:
        """
        Generate new access token from refresh token
        
        Args:
            refresh_token: JWT refresh token string
            
        Returns:
            New access token if refresh token is valid, None otherwise
        """
        payload = self.verify_token(refresh_token)
        if not payload or payload.get("type") != "refresh":
            return None
        
        user_id = payload.get("sub")
        if not user_id:
            return None
        
        try:
            user_id_int = int(user_id)
            # Note: In a real application, you'd fetch the user from repository
            # For now, we'll create a minimal payload
            new_payload: Dict[str, Any] = {
                "sub": user_id,
                "exp": datetime.utcnow() + timedelta(minutes=30),
                "iat": datetime.utcnow(),
            }
            return jwt.encode(new_payload, self._secret_key, algorithm=self._algorithm)
        except (ValueError, TypeError):
            return None

