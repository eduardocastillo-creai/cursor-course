"""
Dependency Injection Container for Orders Module
Provides factory functions for use cases and repositories
"""
from functools import lru_cache
from fastapi import Depends
from .domain.interfaces.repositories import IOrderRepository
from .infrastructure.db.repositories.order_repository import OrderRepository
from .application.create_order import CreateOrder
from .application.get_order import GetOrder
from .application.get_orders import GetOrders
from .application.update_order_status import UpdateOrderStatus
from ..products.domain.interfaces.repositories import IProductRepository
from ..products.infrastructure.db.repositories.product_repository import ProductRepository


# Repository factories
@lru_cache()
def get_order_repository() -> IOrderRepository:
    """
    Factory function for Order Repository
    
    Returns:
        OrderRepository instance (singleton via lru_cache)
    """
    return OrderRepository(db_path="ecommerce.db")


@lru_cache()
def get_product_repository_for_orders() -> IProductRepository:
    """
    Factory function for Product Repository (used by Orders module)
    
    Returns:
        ProductRepository instance (singleton via lru_cache)
    """
    return ProductRepository(db_path="ecommerce.db")


# Use case factories (inject repository dependencies)
def get_create_order(
    order_repo: IOrderRepository = Depends(get_order_repository),
    product_repo: IProductRepository = Depends(get_product_repository_for_orders),
) -> CreateOrder:
    """Factory function for CreateOrder use case"""
    return CreateOrder(order_repository=order_repo, product_repository=product_repo)


def get_get_order(
    repo: IOrderRepository = Depends(get_order_repository),
) -> GetOrder:
    """Factory function for GetOrder use case"""
    return GetOrder(order_repository=repo)


def get_get_orders(
    repo: IOrderRepository = Depends(get_order_repository),
) -> GetOrders:
    """Factory function for GetOrders use case"""
    return GetOrders(order_repository=repo)


def get_update_order_status(
    repo: IOrderRepository = Depends(get_order_repository),
) -> UpdateOrderStatus:
    """Factory function for UpdateOrderStatus use case"""
    return UpdateOrderStatus(order_repository=repo)

