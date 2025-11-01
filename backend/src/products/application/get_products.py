"""
Get Products Use Case
Application layer - orchestrates domain entities and repositories
"""
from typing import List, Optional, Dict, Any
from ...domain.interfaces.repositories import IProductRepository
from ...domain.models.product import Product


class GetProducts:
    """
    Use case for getting multiple products with optional filters
    """
    
    def __init__(self, product_repository: IProductRepository):
        """
        Initialize GetProducts use case
        
        Args:
            product_repository: Product repository (injected via DI)
        """
        self._product_repository = product_repository
    
    async def execute(self, filters: Optional[Dict[str, Any]] = None) -> List[Product]:
        """
        Execute get products use case
        
        Args:
            filters: Optional filters (category, min_price, max_price, search, etc.)
            
        Returns:
            List of Product domain entities
        """
        # Normalize filters
        normalized_filters = self._normalize_filters(filters or {})
        
        # Use repository (interface, not implementation)
        return await self._product_repository.get_all(normalized_filters)
    
    def _normalize_filters(self, filters: Dict[str, Any]) -> Dict[str, Any]:
        """
        Normalize and validate filters
        
        Args:
            filters: Raw filters dictionary
            
        Returns:
            Normalized filters dictionary
        """
        normalized = {}
        
        if 'category' in filters and filters['category']:
            normalized['category'] = str(filters['category']).strip()
        
        if 'min_price' in filters and filters['min_price'] is not None:
            min_price = float(filters['min_price'])
            if min_price < 0:
                raise ValueError("Minimum price cannot be negative")
            normalized['min_price'] = min_price
        
        if 'max_price' in filters and filters['max_price'] is not None:
            max_price = float(filters['max_price'])
            if max_price < 0:
                raise ValueError("Maximum price cannot be negative")
            normalized['max_price'] = max_price
        
        if 'min_price' in normalized and 'max_price' in normalized:
            if normalized['min_price'] > normalized['max_price']:
                raise ValueError("Minimum price cannot be greater than maximum price")
        
        if 'search' in filters and filters['search']:
            normalized['search'] = str(filters['search']).strip()
        
        if 'is_active' in filters and filters['is_active'] is not None:
            normalized['is_active'] = bool(filters['is_active'])
        
        return normalized

