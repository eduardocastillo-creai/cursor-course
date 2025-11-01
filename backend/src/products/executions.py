"""
Dependency Injection Container for Products Module
Provides factory functions for use cases and repositories
"""
from functools import lru_cache
from fastapi import Depends
from .domain.interfaces.repositories import IProductRepository
from .infrastructure.db.repositories.product_repository import ProductRepository
from .application.create_product import CreateProduct
from .application.get_product import GetProduct
from .application.get_products import GetProducts
from .application.update_product import UpdateProduct
from .application.delete_product import DeleteProduct


# Repository factory
@lru_cache()
def get_product_repository() -> IProductRepository:
    """
    Factory function for Product Repository
    
    Returns:
        ProductRepository instance (singleton via lru_cache)
    """
    return ProductRepository(db_path="ecommerce.db")


# Use case factories (inject repository dependency)
def get_create_product(
    repo: IProductRepository = Depends(get_product_repository),
) -> CreateProduct:
    """Factory function for CreateProduct use case"""
    return CreateProduct(product_repository=repo)


def get_get_product(
    repo: IProductRepository = Depends(get_product_repository),
) -> GetProduct:
    """Factory function for GetProduct use case"""
    return GetProduct(product_repository=repo)


def get_get_products(
    repo: IProductRepository = Depends(get_product_repository),
) -> GetProducts:
    """Factory function for GetProducts use case"""
    return GetProducts(product_repository=repo)


def get_update_product(
    repo: IProductRepository = Depends(get_product_repository),
) -> UpdateProduct:
    """Factory function for UpdateProduct use case"""
    return UpdateProduct(product_repository=repo)


def get_delete_product(
    repo: IProductRepository = Depends(get_product_repository),
) -> DeleteProduct:
    """Factory function for DeleteProduct use case"""
    return DeleteProduct(product_repository=repo)

