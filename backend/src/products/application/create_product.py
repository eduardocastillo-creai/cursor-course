"""
Create Product Use Case
Application layer - orchestrates domain entities and repositories
"""
from typing import Optional
from ...domain.interfaces.repositories import IProductRepository
from ...domain.models.product import Product
from ...domain.value_objects.price import Price
from ...domain.value_objects.stock import Stock


class CreateProduct:
    """
    Use case for creating a new product
    
    This is part of the Application layer (use cases).
    It depends only on domain abstractions (repository interface).
    """
    
    def __init__(self, product_repository: IProductRepository):
        """
        Initialize CreateProduct use case
        
        Args:
            product_repository: Product repository (injected via DI)
        """
        self._product_repository = product_repository
    
    async def execute(
        self,
        name: str,
        price: float,
        stock: int,
        category: str,
        description: Optional[str] = None,
    ) -> Product:
        """
        Execute create product use case
        
        Args:
            name: Product name
            price: Product price
            stock: Initial stock quantity
            category: Product category
            description: Product description (optional)
            
        Returns:
            Created Product domain entity
            
        Raises:
            ValueError: If validation fails
        """
        # Business logic validation
        if not name or not name.strip():
            raise ValueError("Product name is required")
        
        if not category or not category.strip():
            raise ValueError("Product category is required")
        
        # Create value objects (they validate themselves)
        try:
            price_vo = Price(price)
            stock_vo = Stock(stock)
        except ValueError as e:
            raise ValueError(f"Invalid product data: {e}")
        
        # Create domain entity
        product = Product(
            id=None,  # Will be assigned by repository
            name=name.strip(),
            price=price_vo,
            stock=stock_vo,
            category=category.strip(),
            description=description.strip() if description else None,
            is_active=True,
        )
        
        # Use repository (interface, not implementation)
        return await self._product_repository.create(product)

