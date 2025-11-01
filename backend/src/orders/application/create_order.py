"""
Create Order Use Case
Application layer - orchestrates domain entities and repositories
"""
from typing import List, Dict, Any
from ...domain.interfaces.repositories import IOrderRepository
from ...domain.models.order import Order, OrderItem, OrderStatus
from ...domain.value_objects.shipping_address import ShippingAddress
from ...products.domain.value_objects.price import Price
from ...products.domain.interfaces.repositories import IProductRepository


class CreateOrder:
    """
    Use case for creating a new order
    
    This is part of the Application layer (use cases).
    It depends only on domain abstractions (repository interfaces).
    """
    
    def __init__(
        self,
        order_repository: IOrderRepository,
        product_repository: IProductRepository,
    ):
        """
        Initialize CreateOrder use case
        
        Args:
            order_repository: Order repository (injected via DI)
            product_repository: Product repository (injected via DI) - needed to validate products
        """
        self._order_repository = order_repository
        self._product_repository = product_repository
    
    async def execute(
        self,
        user_id: int,
        items: List[Dict[str, Any]],  # [{"product_id": 1, "quantity": 2}, ...]
        shipping_address: Dict[str, str],
        payment_method: str,
    ) -> Order:
        """
        Execute create order use case
        
        Args:
            user_id: User ID placing the order
            items: List of order items (product_id and quantity)
            shipping_address: Shipping address dictionary
            payment_method: Payment method
            
        Returns:
            Created Order domain entity
            
        Raises:
            ValueError: If validation fails
            LookupError: If product not found
        """
        if user_id <= 0:
            raise ValueError("User ID must be greater than 0")
        
        if not items or len(items) == 0:
            raise ValueError("Order must have at least one item")
        
        if not payment_method or not payment_method.strip():
            raise ValueError("Payment method is required")
        
        # Create shipping address value object
        try:
            shipping_address_vo = ShippingAddress(
                street=shipping_address["street"],
                city=shipping_address["city"],
                state=shipping_address["state"],
                zip_code=shipping_address["zip_code"],
                country=shipping_address.get("country", "United States"),
            )
        except (KeyError, ValueError) as e:
            raise ValueError(f"Invalid shipping address: {e}")
        
        # Validate products and create order items
        order_items = []
        for item_data in items:
            product_id = item_data.get("product_id")
            quantity = item_data.get("quantity")
            
            if not product_id or product_id <= 0:
                raise ValueError("Invalid product_id in order items")
            
            if not quantity or quantity <= 0:
                raise ValueError("Quantity must be greater than 0")
            
            # Get product from repository to validate and get current price
            product = await self._product_repository.get_by_id(product_id)
            if not product:
                raise LookupError(f"Product with ID {product_id} not found")
            
            # Check if product can be purchased
            if not product.can_be_purchased(quantity):
                raise ValueError(
                    f"Insufficient stock for product {product.name}. Available: {product.stock.available}, Requested: {quantity}"
                )
            
            # Create order item with product snapshot
            order_item = OrderItem(
                id=None,  # Will be assigned by repository
                product_id=product.id,
                product_name=product.name,
                quantity=quantity,
                unit_price=product.price,  # Price at time of order
                product_image_url=None,  # Could add product.image_url if available
            )
            
            order_items.append(order_item)
        
        # Create domain entity
        order = Order(
            id=None,  # Will be assigned by repository
            user_id=user_id,
            items=order_items,
            shipping_address=shipping_address_vo,
            payment_method=payment_method,
            status=OrderStatus.PENDING,
        )
        
        # Use repository (interface, not implementation)
        created_order = await self._order_repository.create(order)
        
        # Record business metric
        from ....shared.metrics.prometheus import MetricsCollector
        MetricsCollector.record_order_created()
        
        # Reduce stock for each product (side effect - could be in a transaction)
        for item in order_items:
            product = await self._product_repository.get_by_id(item.product_id)
            if product:
                product.reduce_stock(item.quantity)
                await self._product_repository.update(product)
        
        return created_order

