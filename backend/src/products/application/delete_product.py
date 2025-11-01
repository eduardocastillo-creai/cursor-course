"""
Delete Product Use Case
Application layer - orchestrates domain entities and repositories
"""
from ...domain.interfaces.repositories import IProductRepository


class DeleteProduct:
    """
    Use case for deleting (soft delete) a product
    """
    
    def __init__(self, product_repository: IProductRepository):
        """
        Initialize DeleteProduct use case
        
        Args:
            product_repository: Product repository (injected via DI)
        """
        self._product_repository = product_repository
    
    async def execute(self, product_id: int) -> bool:
        """
        Execute delete product use case (soft delete)
        
        Args:
            product_id: Product ID to delete
            
        Returns:
            True if deleted, False if not found
            
        Raises:
            ValueError: If product_id is invalid
        """
        if product_id <= 0:
            raise ValueError("Product ID must be greater than 0")
        
        # Use repository (interface, not implementation)
        # Soft delete is handled by repository
        return await self._product_repository.delete(product_id)

