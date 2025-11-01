"""
Dependency Injection Container for Users Module
Provides factory functions for use cases and repositories
"""
from functools import lru_cache
from fastapi import Depends
from .domain.interfaces.repositories import IUserRepository
from .infrastructure.db.repositories.user_repository import UserRepository
from .application.register_user import RegisterUser
from .application.login_user import LoginUser
from .application.get_user_profile import GetUserProfile


# Repository factory
@lru_cache()
def get_user_repository() -> IUserRepository:
    """
    Factory function for User Repository
    
    Returns:
        UserRepository instance (singleton via lru_cache)
    """
    return UserRepository(db_path="ecommerce.db")


# Use case factories (inject repository dependency)
def get_register_user(
    repo: IUserRepository = Depends(get_user_repository),
) -> RegisterUser:
    """Factory function for RegisterUser use case"""
    return RegisterUser(user_repository=repo)


def get_login_user(
    repo: IUserRepository = Depends(get_user_repository),
) -> LoginUser:
    """Factory function for LoginUser use case"""
    return LoginUser(user_repository=repo)


def get_get_user_profile(
    repo: IUserRepository = Depends(get_user_repository),
) -> GetUserProfile:
    """Factory function for GetUserProfile use case"""
    return GetUserProfile(user_repository=repo)

