"""
Get Orders Use Case
Application layer - orchestrates domain entities and repositories
"""
from typing import List, Optional, Dict, Any
from ...domain.interfaces.repositories import IOrderRepository
from ...domain.models.order import Order


class GetOrders:
    """
    Use case for getting multiple orders with optional filters
    """
    
    def __init__(self, order_repository: IOrderRepository):
        """
        Initialize GetOrders use case
        
        Args:
            order_repository: Order repository (injected via DI)
        """
        self._order_repository = order_repository
    
    async def execute(
        self,
        user_id: Optional[int] = None,
        filters: Optional[Dict[str, Any]] = None,
    ) -> List[Order]:
        """
        Execute get orders use case
        
        Args:
            user_id: Optional user ID to filter orders by user
            filters: Optional filters (status, date range, etc.)
            
        Returns:
            List of Order domain entities
        """
        # If user_id provided, get user's orders
        if user_id:
            return await self._order_repository.get_by_user_id(user_id, filters)
        
        # Otherwise get all orders (admin function)
        return await self._order_repository.get_all(filters)

