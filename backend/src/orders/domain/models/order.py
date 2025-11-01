"""
Order Domain Entity
Rich domain model with business logic
"""
from typing import List, Optional
from datetime import datetime
from enum import Enum
from ..value_objects.shipping_address import ShippingAddress
from ...products.domain.value_objects.price import Price
from .order_item import OrderItem


class OrderStatus(Enum):
    """Order status enumeration"""
    PENDING = "pending"
    CONFIRMED = "confirmed"
    PROCESSING = "processing"
    SHIPPED = "shipped"
    DELIVERED = "delivered"
    CANCELLED = "cancelled"


class Order:
    """
    Order domain entity with business logic
    
    Rules:
    - Order must have at least one item
    - Total amount = subtotal + tax + shipping
    - Only pending orders can be cancelled
    - Cannot modify order after confirmation
    """
    
    def __init__(
        self,
        id: Optional[int],
        user_id: int,
        items: List[OrderItem],
        shipping_address: ShippingAddress,
        payment_method: str,
        status: OrderStatus = OrderStatus.PENDING,
        tracking_number: Optional[str] = None,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        """
        Initialize Order domain entity
        
        Args:
            id: Order ID (None for new orders)
            user_id: User ID who placed the order
            items: List of order items
            shipping_address: Shipping address value object
            payment_method: Payment method (e.g., "credit_card", "paypal")
            status: Order status (default: PENDING)
            tracking_number: Shipping tracking number (optional)
            created_at: Creation timestamp
            updated_at: Last update timestamp
        """
        if user_id <= 0:
            raise ValueError("User ID must be greater than 0")
        
        if not items or len(items) == 0:
            raise ValueError("Order must have at least one item")
        
        if not payment_method or not payment_method.strip():
            raise ValueError("Payment method is required")
        
        self._id = id
        self._user_id = user_id
        self._items = items
        self._shipping_address = shipping_address
        self._payment_method = payment_method.strip()
        self._status = status
        self._tracking_number = tracking_number
        self._created_at = created_at or datetime.utcnow()
        self._updated_at = updated_at or datetime.utcnow()
        
        # Calculate totals (immutable calculations)
        self._calculate_totals()
    
    @property
    def id(self) -> Optional[int]:
        """Get order ID"""
        return self._id
    
    @property
    def user_id(self) -> int:
        """Get user ID"""
        return self._user_id
    
    @property
    def items(self) -> List[OrderItem]:
        """Get order items (immutable list)"""
        return list(self._items)
    
    @property
    def shipping_address(self) -> ShippingAddress:
        """Get shipping address"""
        return self._shipping_address
    
    @property
    def payment_method(self) -> str:
        """Get payment method"""
        return self._payment_method
    
    @property
    def status(self) -> OrderStatus:
        """Get order status"""
        return self._status
    
    @property
    def tracking_number(self) -> Optional[str]:
        """Get tracking number"""
        return self._tracking_number
    
    @property
    def subtotal(self) -> Price:
        """Get order subtotal"""
        return self._subtotal
    
    @property
    def tax_amount(self) -> Price:
        """Get tax amount"""
        return self._tax_amount
    
    @property
    def shipping_amount(self) -> Price:
        """Get shipping amount"""
        return self._shipping_amount
    
    @property
    def total_amount(self) -> Price:
        """Get total amount"""
        return self._total_amount
    
    @property
    def created_at(self) -> datetime:
        """Get creation timestamp"""
        return self._created_at
    
    @property
    def updated_at(self) -> datetime:
        """Get last update timestamp"""
        return self._updated_at
    
    def _calculate_totals(self) -> None:
        """Calculate order totals"""
        # Calculate subtotal (sum of all items)
        self._subtotal = Price(0)
        for item in self._items:
            self._subtotal = self._subtotal + item.calculate_total()
        
        # Calculate tax (10% of subtotal)
        tax_rate = 0.10
        self._tax_amount = self._subtotal.add_tax(tax_rate * 100) - self._subtotal
        
        # Calculate shipping (free over $100, otherwise $10)
        if self._subtotal.value > 100:
            self._shipping_amount = Price(0)
        else:
            self._shipping_amount = Price(10.0)
        
        # Calculate total
        self._total_amount = self._subtotal + self._tax_amount + self._shipping_amount
    
    def confirm(self) -> None:
        """
        Confirm order (move from pending to confirmed)
        
        Raises:
            ValueError: If order is not in pending status
        """
        if self._status != OrderStatus.PENDING:
            raise ValueError(f"Cannot confirm order with status {self._status.value}")
        
        self._status = OrderStatus.CONFIRMED
        self._touch()
    
    def start_processing(self) -> None:
        """
        Start processing order (move from confirmed to processing)
        
        Raises:
            ValueError: If order is not in confirmed status
        """
        if self._status != OrderStatus.CONFIRMED:
            raise ValueError(f"Cannot process order with status {self._status.value}")
        
        self._status = OrderStatus.PROCESSING
        self._touch()
    
    def ship(self, tracking_number: str) -> None:
        """
        Mark order as shipped
        
        Args:
            tracking_number: Shipping tracking number
            
        Raises:
            ValueError: If order is not in processing status
        """
        if self._status != OrderStatus.PROCESSING:
            raise ValueError(f"Cannot ship order with status {self._status.value}")
        
        if not tracking_number or not tracking_number.strip():
            raise ValueError("Tracking number is required")
        
        self._status = OrderStatus.SHIPPED
        self._tracking_number = tracking_number.strip()
        self._touch()
    
    def mark_delivered(self) -> None:
        """
        Mark order as delivered
        
        Raises:
            ValueError: If order is not shipped
        """
        if self._status != OrderStatus.SHIPPED:
            raise ValueError(f"Cannot mark delivered order with status {self._status.value}")
        
        self._status = OrderStatus.DELIVERED
        self._touch()
    
    def cancel(self) -> None:
        """
        Cancel order (only pending orders can be cancelled)
        
        Raises:
            ValueError: If order cannot be cancelled
        """
        if self._status == OrderStatus.CANCELLED:
            raise ValueError("Order is already cancelled")
        
        if self._status != OrderStatus.PENDING:
            raise ValueError(f"Cannot cancel order with status {self._status.value}. Only pending orders can be cancelled")
        
        self._status = OrderStatus.CANCELLED
        self._touch()
    
    def can_be_cancelled(self) -> bool:
        """Check if order can be cancelled"""
        return self._status == OrderStatus.PENDING
    
    def can_be_modified(self) -> bool:
        """Check if order can be modified"""
        return self._status == OrderStatus.PENDING
    
    def _touch(self) -> None:
        """Update the updated_at timestamp"""
        self._updated_at = datetime.utcnow()
    
    def __eq__(self, other) -> bool:
        """Equality comparison by ID"""
        if not isinstance(other, Order):
            return False
        return self._id is not None and self._id == other._id
    
    def __repr__(self) -> str:
        return f"Order(id={self._id}, user_id={self._user_id}, status={self._status.value}, total={self._total_amount})"

