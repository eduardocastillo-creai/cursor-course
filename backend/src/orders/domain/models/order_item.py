"""
Order Item Domain Entity
Represents a single item in an order
"""
from typing import Optional
from ...products.domain.value_objects.price import Price


class OrderItem:
    """
    Order item domain entity
    
    This represents a single product in an order with quantity and pricing.
    Note: We reference product by ID to avoid direct dependency between modules.
    """
    
    def __init__(
        self,
        id: Optional[int],
        product_id: int,
        product_name: str,
        quantity: int,
        unit_price: Price,
        product_image_url: Optional[str] = None,
    ):
        """
        Initialize OrderItem domain entity
        
        Args:
            id: Order item ID (None for new items)
            product_id: Product ID (reference to products module)
            product_name: Product name (snapshot at time of order)
            quantity: Quantity ordered
            unit_price: Price per unit at time of order
            product_image_url: Product image URL (snapshot)
        """
        if product_id <= 0:
            raise ValueError("Product ID must be greater than 0")
        
        if not product_name or not product_name.strip():
            raise ValueError("Product name is required")
        
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")
        
        self._id = id
        self._product_id = product_id
        self._product_name = product_name.strip()
        self._quantity = quantity
        self._unit_price = unit_price
        self._product_image_url = product_image_url
    
    @property
    def id(self) -> Optional[int]:
        """Get order item ID"""
        return self._id
    
    @property
    def product_id(self) -> int:
        """Get product ID"""
        return self._product_id
    
    @property
    def product_name(self) -> str:
        """Get product name"""
        return self._product_name
    
    @property
    def quantity(self) -> int:
        """Get quantity"""
        return self._quantity
    
    @property
    def unit_price(self) -> Price:
        """Get unit price"""
        return self._unit_price
    
    @property
    def product_image_url(self) -> Optional[str]:
        """Get product image URL"""
        return self._product_image_url
    
    def calculate_total(self) -> Price:
        """
        Calculate total price for this order item
        
        Returns:
            Total Price value object (unit_price * quantity)
        """
        return self._unit_price * self._quantity
    
    def __eq__(self, other) -> bool:
        """Equality comparison by ID"""
        if not isinstance(other, OrderItem):
            return False
        return self._id is not None and self._id == other._id
    
    def __repr__(self) -> str:
        return f"OrderItem(id={self._id}, product_id={self._product_id}, quantity={self._quantity})"

