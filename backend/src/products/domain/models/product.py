"""
Product Domain Entity
Rich domain model with business logic and behavior
"""
from typing import Optional
from datetime import datetime
from ..value_objects.price import Price
from ..value_objects.stock import Stock


class Product:
    """
    Product domain entity with business logic
    
    This is NOT a Pydantic model - it's a domain entity with behavior.
    DTOs (Pydantic models) are used for API boundaries.
    """
    
    def __init__(
        self,
        id: Optional[int],
        name: str,
        price: Price,
        stock: Stock,
        category: str,
        description: Optional[str] = None,
        is_active: bool = True,
        created_at: Optional[datetime] = None,
        updated_at: Optional[datetime] = None,
    ):
        """
        Initialize Product domain entity
        
        Args:
            id: Product ID (None for new products)
            name: Product name
            price: Price value object
            stock: Stock value object
            category: Product category
            description: Product description
            is_active: Whether product is active
            created_at: Creation timestamp
            updated_at: Last update timestamp
        """
        if not name or not name.strip():
            raise ValueError("Product name is required and cannot be empty")
        
        if not category or not category.strip():
            raise ValueError("Product category is required and cannot be empty")
        
        self._id = id
        self._name = name.strip()
        self._price = price
        self._stock = stock
        self._category = category.strip()
        self._description = description.strip() if description else None
        self._is_active = is_active
        self._created_at = created_at or datetime.utcnow()
        self._updated_at = updated_at or datetime.utcnow()
    
    @property
    def id(self) -> Optional[int]:
        """Get product ID"""
        return self._id
    
    @property
    def name(self) -> str:
        """Get product name"""
        return self._name
    
    @property
    def price(self) -> Price:
        """Get product price (value object)"""
        return self._price
    
    @property
    def stock(self) -> Stock:
        """Get product stock (value object)"""
        return self._stock
    
    @property
    def category(self) -> str:
        """Get product category"""
        return self._category
    
    @property
    def description(self) -> Optional[str]:
        """Get product description"""
        return self._description
    
    @property
    def is_active(self) -> bool:
        """Check if product is active"""
        return self._is_active
    
    @property
    def created_at(self) -> datetime:
        """Get creation timestamp"""
        return self._created_at
    
    @property
    def updated_at(self) -> datetime:
        """Get last update timestamp"""
        return self._updated_at
    
    def apply_discount(self, percentage: float) -> None:
        """
        Apply discount to product price
        
        Args:
            percentage: Discount percentage (0-100)
            
        Raises:
            ValueError: If percentage is invalid
        """
        self._price = self._price.apply_discount(percentage)
        self._touch()
    
    def update_price(self, new_price: Price) -> None:
        """
        Update product price
        
        Args:
            new_price: New Price value object
        """
        self._price = new_price
        self._touch()
    
    def reduce_stock(self, quantity: int) -> None:
        """
        Reduce product stock
        
        Args:
            quantity: Quantity to reduce
            
        Raises:
            ValueError: If insufficient stock
        """
        self._stock = self._stock.reduce(quantity)
        self._touch()
    
    def add_stock(self, quantity: int) -> None:
        """
        Add stock to product
        
        Args:
            quantity: Quantity to add
        """
        self._stock = self._stock.add(quantity)
        self._touch()
    
    def deactivate(self) -> None:
        """Deactivate product (soft delete)"""
        self._is_active = False
        self._touch()
    
    def activate(self) -> None:
        """Activate product"""
        self._is_active = True
        self._touch()
    
    def can_be_purchased(self, quantity: int) -> bool:
        """
        Check if product can be purchased in requested quantity
        
        Args:
            quantity: Requested quantity
            
        Returns:
            True if product can be purchased, False otherwise
        """
        if not self._is_active:
            return False
        
        return self._stock.is_available(quantity)
    
    def calculate_total_price(self, quantity: int) -> Price:
        """
        Calculate total price for given quantity
        
        Args:
            quantity: Quantity to calculate price for
            
        Returns:
            Total Price value object
            
        Raises:
            ValueError: If quantity is invalid or insufficient stock
        """
        if quantity <= 0:
            raise ValueError("Quantity must be greater than 0")
        
        if not self.can_be_purchased(quantity):
            raise ValueError(f"Cannot purchase {quantity} units. Available: {self._stock.available}")
        
        return self._price * quantity
    
    def _touch(self) -> None:
        """Update the updated_at timestamp"""
        self._updated_at = datetime.utcnow()
    
    def __eq__(self, other) -> bool:
        """Equality comparison by ID"""
        if not isinstance(other, Product):
            return False
        return self._id is not None and self._id == other._id
    
    def __repr__(self) -> str:
        return f"Product(id={self._id}, name='{self._name}', price={self._price}, stock={self._stock})"

