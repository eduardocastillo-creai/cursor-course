"""
Order Repository Interface
Defines the contract for order data access (abstraction)
"""
from abc import ABC, abstractmethod
from typing import List, Optional, Dict, Any
from ..models.order import Order


class IOrderRepository(ABC):
    """
    Order repository interface
    
    Defines the contract for order data access operations.
    Implementation is in infrastructure layer.
    """
    
    @abstractmethod
    async def create(self, order: Order) -> Order:
        """
        Create a new order
        
        Args:
            order: Order domain entity (without ID)
            
        Returns:
            Created order with assigned ID
        """
        pass
    
    @abstractmethod
    async def get_by_id(self, order_id: int) -> Optional[Order]:
        """
        Get order by ID
        
        Args:
            order_id: Order ID
            
        Returns:
            Order if found, None otherwise
        """
        pass
    
    @abstractmethod
    async def get_by_user_id(self, user_id: int, filters: Optional[Dict[str, Any]] = None) -> List[Order]:
        """
        Get orders for a specific user
        
        Args:
            user_id: User ID
            filters: Optional filters (status, date range, etc.)
            
        Returns:
            List of orders for the user
        """
        pass
    
    @abstractmethod
    async def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Order]:
        """
        Get all orders with optional filters (admin only)
        
        Args:
            filters: Optional filters (status, user_id, date range, etc.)
            
        Returns:
            List of orders
        """
        pass
    
    @abstractmethod
    async def update(self, order: Order) -> Order:
        """
        Update existing order
        
        Args:
            order: Order domain entity with updated values
            
        Returns:
            Updated order
        """
        pass
    
    @abstractmethod
    async def exists(self, order_id: int) -> bool:
        """
        Check if order exists
        
        Args:
            order_id: Order ID to check
            
        Returns:
            True if exists, False otherwise
        """
        pass

