"""
Update Order Status Use Case
Application layer - orchestrates domain entities and repositories
"""
from typing import Optional
from ...domain.interfaces.repositories import IOrderRepository
from ...domain.models.order import Order, OrderStatus


class UpdateOrderStatus:
    """
    Use case for updating order status (workflow transitions)
    """
    
    def __init__(self, order_repository: IOrderRepository):
        """
        Initialize UpdateOrderStatus use case
        
        Args:
            order_repository: Order repository (injected via DI)
        """
        self._order_repository = order_repository
    
    async def execute(
        self,
        order_id: int,
        new_status: str,
        tracking_number: Optional[str] = None,
    ) -> Order:
        """
        Execute update order status use case
        
        Args:
            order_id: Order ID to update
            new_status: New status (pending, confirmed, processing, shipped, delivered, cancelled)
            tracking_number: Optional tracking number (required for shipped status)
            
        Returns:
            Updated Order domain entity
            
        Raises:
            ValueError: If validation fails
            LookupError: If order not found
        """
        if order_id <= 0:
            raise ValueError("Order ID must be greater than 0")
        
        # Get existing order
        order = await self._order_repository.get_by_id(order_id)
        if not order:
            raise LookupError(f"Order with ID {order_id} not found")
        
        # Convert string status to enum
        try:
            status_enum = OrderStatus(new_status.lower())
        except ValueError:
            raise ValueError(f"Invalid order status: {new_status}")
        
        # Execute status transition based on new status
        if status_enum == OrderStatus.CONFIRMED:
            order.confirm()
        elif status_enum == OrderStatus.PROCESSING:
            order.start_processing()
        elif status_enum == OrderStatus.SHIPPED:
            if not tracking_number:
                raise ValueError("Tracking number is required when shipping order")
            order.ship(tracking_number)
        elif status_enum == OrderStatus.DELIVERED:
            order.mark_delivered()
        elif status_enum == OrderStatus.CANCELLED:
            order.cancel()
        # PENDING status cannot be set manually (only on creation)
        
        # Use repository (interface, not implementation)
        return await self._order_repository.update(order)

