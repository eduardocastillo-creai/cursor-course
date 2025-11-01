"""
Stock Value Object
Immutable value object for representing product inventory with business rules
"""
from typing import Optional


class Stock:
    """
    Stock value object - immutable and validates business rules
    
    Rules:
    - Stock cannot be negative
    - Stock supports reduction and addition operations
    - Stock tracks available quantity
    """
    
    def __init__(self, quantity: int):
        """
        Initialize Stock value object
        
        Args:
            quantity: Stock quantity (non-negative integer)
            
        Raises:
            ValueError: If quantity is negative
        """
        if quantity < 0:
            raise ValueError("Stock quantity cannot be negative")
        
        self._quantity = quantity
    
    @property
    def available(self) -> int:
        """Get available stock quantity"""
        return self._quantity
    
    def is_available(self, requested: int) -> bool:
        """
        Check if requested quantity is available
        
        Args:
            requested: Quantity requested
            
        Returns:
            True if requested quantity is available, False otherwise
        """
        if requested < 0:
            return False
        return self._quantity >= requested
    
    def is_out_of_stock(self) -> bool:
        """Check if stock is out"""
        return self._quantity == 0
    
    def reduce(self, quantity: int) -> 'Stock':
        """
        Reduce stock and return new Stock instance (immutable)
        
        Args:
            quantity: Quantity to reduce
            
        Returns:
            New Stock instance with reduced quantity
            
        Raises:
            ValueError: If quantity is negative or exceeds available stock
        """
        if quantity < 0:
            raise ValueError("Cannot reduce stock by negative quantity")
        
        if quantity > self._quantity:
            raise ValueError(f"Insufficient stock. Available: {self._quantity}, Requested: {quantity}")
        
        return Stock(self._quantity - quantity)
    
    def add(self, quantity: int) -> 'Stock':
        """
        Add stock and return new Stock instance (immutable)
        
        Args:
            quantity: Quantity to add
            
        Returns:
            New Stock instance with increased quantity
            
        Raises:
            ValueError: If quantity is negative
        """
        if quantity < 0:
            raise ValueError("Cannot add negative quantity to stock")
        
        return Stock(self._quantity + quantity)
    
    def __eq__(self, other) -> bool:
        """Equality comparison by quantity"""
        if not isinstance(other, Stock):
            return False
        return self._quantity == other._quantity
    
    def __lt__(self, other) -> bool:
        """Less than comparison"""
        if not isinstance(other, Stock):
            return NotImplemented
        return self._quantity < other._quantity
    
    def __le__(self, other) -> bool:
        """Less than or equal comparison"""
        if not isinstance(other, Stock):
            return NotImplemented
        return self._quantity <= other._quantity
    
    def __gt__(self, other) -> bool:
        """Greater than comparison"""
        if not isinstance(other, Stock):
            return NotImplemented
        return self._quantity > other._quantity
    
    def __ge__(self, other) -> bool:
        """Greater than or equal comparison"""
        if not isinstance(other, Stock):
            return NotImplemented
        return self._quantity >= other._quantity
    
    def __repr__(self) -> str:
        return f"Stock({self._quantity})"
    
    def __str__(self) -> str:
        return str(self._quantity)

