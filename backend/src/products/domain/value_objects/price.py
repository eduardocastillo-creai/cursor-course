"""
Price Value Object
Immutable value object for representing product prices with business rules
"""
from decimal import Decimal
from typing import Optional


class Price:
    """
    Price value object - immutable and validates business rules
    
    Rules:
    - Price cannot be negative
    - Price is stored as Decimal for precision (not float)
    - Price supports discount operations
    """
    
    def __init__(self, value: float | Decimal | int):
        """
        Initialize Price value object
        
        Args:
            value: Price value (float, Decimal, or int)
            
        Raises:
            ValueError: If price is negative
        """
        if value < 0:
            raise ValueError("Price cannot be negative")
        
        # Use Decimal for precise currency calculations
        self._value = Decimal(str(value)).quantize(Decimal('0.01'))
    
    @property
    def value(self) -> float:
        """Get price as float"""
        return float(self._value)
    
    @property
    def decimal_value(self) -> Decimal:
        """Get price as Decimal for calculations"""
        return self._value
    
    def apply_discount(self, percentage: float) -> 'Price':
        """
        Apply discount and return new Price instance (immutable)
        
        Args:
            percentage: Discount percentage (0-100)
            
        Returns:
            New Price instance with discount applied
            
        Raises:
            ValueError: If percentage is out of range
        """
        if percentage < 0 or percentage > 100:
            raise ValueError("Discount percentage must be between 0 and 100")
        
        discount_multiplier = Decimal('1') - (Decimal(str(percentage)) / Decimal('100'))
        discounted_value = self._value * discount_multiplier
        return Price(float(discounted_value))
    
    def add_tax(self, tax_rate: float) -> 'Price':
        """
        Add tax and return new Price instance
        
        Args:
            tax_rate: Tax rate as percentage (e.g., 10 for 10%)
            
        Returns:
            New Price instance with tax added
        """
        if tax_rate < 0:
            raise ValueError("Tax rate cannot be negative")
        
        tax_multiplier = Decimal('1') + (Decimal(str(tax_rate)) / Decimal('100'))
        taxed_value = self._value * tax_multiplier
        return Price(float(taxed_value))
    
    def __eq__(self, other) -> bool:
        """Equality comparison by value"""
        if not isinstance(other, Price):
            return False
        return self._value == other._value
    
    def __lt__(self, other) -> bool:
        """Less than comparison"""
        if not isinstance(other, Price):
            return NotImplemented
        return self._value < other._value
    
    def __le__(self, other) -> bool:
        """Less than or equal comparison"""
        if not isinstance(other, Price):
            return NotImplemented
        return self._value <= other._value
    
    def __gt__(self, other) -> bool:
        """Greater than comparison"""
        if not isinstance(other, Price):
            return NotImplemented
        return self._value > other._value
    
    def __ge__(self, other) -> bool:
        """Greater than or equal comparison"""
        if not isinstance(other, Price):
            return NotImplemented
        return self._value >= other._value
    
    def __add__(self, other) -> 'Price':
        """Add two prices"""
        if not isinstance(other, Price):
            return NotImplemented
        return Price(float(self._value + other._value))
    
    def __mul__(self, other) -> 'Price':
        """Multiply price by number"""
        if not isinstance(other, (int, float, Decimal)):
            return NotImplemented
        return Price(float(self._value * Decimal(str(other))))
    
    def __repr__(self) -> str:
        return f"Price({self._value})"
    
    def __str__(self) -> str:
        return f"${self._value:.2f}"

