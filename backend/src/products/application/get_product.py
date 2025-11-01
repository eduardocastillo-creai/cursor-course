"""
Get Product Use Case
Application layer - orchestrates domain entities and repositories
"""
from typing import Optional
from ...domain.interfaces.repositories import IProductRepository
from ...domain.models.product import Product


class GetProduct:
    """
    Use case for getting a single product by ID
    """
    
    def __init__(self, product_repository: IProductRepository):
        """
        Initialize GetProduct use case
        
        Args:
            product_repository: Product repository (injected via DI)
        """
        self._product_repository = product_repository
    
    async def execute(self, product_id: int) -> Product:
        """
        Execute get product use case
        
        Args:
            product_id: Product ID
            
        Returns:
            Product domain entity
            
        Raises:
            ValueError: If product_id is invalid
            LookupError: If product not found
        """
        if product_id <= 0:
            raise ValueError("Product ID must be greater than 0")
        
        product = await self._product_repository.get_by_id(product_id)
        
        if not product:
            raise LookupError(f"Product with ID {product_id} not found")
        
        # Record business metric
        from ....shared.metrics.prometheus import MetricsCollector
        MetricsCollector.record_product_viewed(product_id)
        
        return product

