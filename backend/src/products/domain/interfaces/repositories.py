"""
Product Repository Interface
Defines the contract for product data access (abstraction)
"""
from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any
from ..models.product import Product


class IProductRepository(ABC):
    """
    Product repository interface
    
    Defines the contract for product data access operations.
    Implementation is in infrastructure layer.
    """
    
    @abstractmethod
    async def create(self, product: Product) -> Product:
        """
        Create a new product
        
        Args:
            product: Product domain entity (without ID)
            
        Returns:
            Created product with assigned ID
        """
        pass
    
    @abstractmethod
    async def get_by_id(self, product_id: int) -> Optional[Product]:
        """
        Get product by ID
        
        Args:
            product_id: Product ID
            
        Returns:
            Product if found, None otherwise
        """
        pass
    
    @abstractmethod
    async def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Product]:
        """
        Get all products with optional filters
        
        Args:
            filters: Optional filters (category, min_price, max_price, search, etc.)
            
        Returns:
            List of products matching filters
        """
        pass
    
    @abstractmethod
    async def update(self, product: Product) -> Product:
        """
        Update existing product
        
        Args:
            product: Product domain entity with updated values
            
        Returns:
            Updated product
        """
        pass
    
    @abstractmethod
    async def delete(self, product_id: int) -> bool:
        """
        Delete product (soft delete)
        
        Args:
            product_id: Product ID to delete
            
        Returns:
            True if deleted, False if not found
        """
        pass
    
    @abstractmethod
    async def exists(self, product_id: int) -> bool:
        """
        Check if product exists
        
        Args:
            product_id: Product ID to check
            
        Returns:
            True if exists, False otherwise
        """
        pass

