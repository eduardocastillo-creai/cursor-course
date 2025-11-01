"""
Get Order Use Case
Application layer - orchestrates domain entities and repositories
"""
from typing import Optional
from ...domain.interfaces.repositories import IOrderRepository
from ...domain.models.order import Order


class GetOrder:
    """
    Use case for getting a single order by ID
    """
    
    def __init__(self, order_repository: IOrderRepository):
        """
        Initialize GetOrder use case
        
        Args:
            order_repository: Order repository (injected via DI)
        """
        self._order_repository = order_repository
    
    async def execute(self, order_id: int, user_id: Optional[int] = None) -> Order:
        """
        Execute get order use case
        
        Args:
            order_id: Order ID
            user_id: Optional user ID for authorization check
            
        Returns:
            Order domain entity
            
        Raises:
            ValueError: If order_id is invalid
            LookupError: If order not found
            PermissionError: If user doesn't own the order (when user_id provided)
        """
        if order_id <= 0:
            raise ValueError("Order ID must be greater than 0")
        
        order = await self._order_repository.get_by_id(order_id)
        
        if not order:
            raise LookupError(f"Order with ID {order_id} not found")
        
        # Authorization check
        if user_id is not None and order.user_id != user_id:
            raise PermissionError("You do not have permission to access this order")
        
        return order

