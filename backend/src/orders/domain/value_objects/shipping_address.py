"""
Shipping Address Value Object
Immutable value object for shipping addresses
"""
from typing import Optional


class ShippingAddress:
    """
    Shipping address value object - immutable
    
    Rules:
    - All fields required
    - Zip code must be valid format
    """
    
    def __init__(
        self,
        street: str,
        city: str,
        state: str,
        zip_code: str,
        country: str = "United States",
    ):
        """
        Initialize ShippingAddress value object
        
        Args:
            street: Street address
            city: City name
            state: State/Province
            zip_code: Zip/Postal code
            country: Country name
            
        Raises:
            ValueError: If any required field is empty
        """
        if not street or not street.strip():
            raise ValueError("Street address is required")
        
        if not city or not city.strip():
            raise ValueError("City is required")
        
        if not state or not state.strip():
            raise ValueError("State is required")
        
        if not zip_code or not zip_code.strip():
            raise ValueError("Zip code is required")
        
        if not country or not country.strip():
            raise ValueError("Country is required")
        
        # Validate zip code format (basic validation)
        if len(zip_code.strip()) < 5:
            raise ValueError("Zip code must be at least 5 characters")
        
        self._street = street.strip()
        self._city = city.strip()
        self._state = state.strip()
        self._zip_code = zip_code.strip()
        self._country = country.strip()
    
    @property
    def street(self) -> str:
        """Get street address"""
        return self._street
    
    @property
    def city(self) -> str:
        """Get city"""
        return self._city
    
    @property
    def state(self) -> str:
        """Get state"""
        return self._state
    
    @property
    def zip_code(self) -> str:
        """Get zip code"""
        return self._zip_code
    
    @property
    def country(self) -> str:
        """Get country"""
        return self._country
    
    def __eq__(self, other) -> bool:
        """Equality comparison by value"""
        if not isinstance(other, ShippingAddress):
            return False
        return (
            self._street == other._street
            and self._city == other._city
            and self._state == other._state
            and self._zip_code == other._zip_code
            and self._country == other._country
        )
    
    def __repr__(self) -> str:
        return f"ShippingAddress(street='{self._street}', city='{self._city}', state='{self._state}')"
    
    def __str__(self) -> str:
        return f"{self._street}, {self._city}, {self._state} {self._zip_code}, {self._country}"

