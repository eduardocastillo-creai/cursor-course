"""
Update Product Use Case
Application layer - orchestrates domain entities and repositories
"""
from typing import Optional
from ...domain.interfaces.repositories import IProductRepository
from ...domain.models.product import Product
from ...domain.value_objects.price import Price
from ...domain.value_objects.stock import Stock


class UpdateProduct:
    """
    Use case for updating an existing product
    """
    
    def __init__(self, product_repository: IProductRepository):
        """
        Initialize UpdateProduct use case
        
        Args:
            product_repository: Product repository (injected via DI)
        """
        self._product_repository = product_repository
    
    async def execute(
        self,
        product_id: int,
        name: Optional[str] = None,
        price: Optional[float] = None,
        stock: Optional[int] = None,
        category: Optional[str] = None,
        description: Optional[str] = None,
        is_active: Optional[bool] = None,
    ) -> Product:
        """
        Execute update product use case
        
        Args:
            product_id: Product ID to update
            name: New product name (optional)
            price: New product price (optional)
            stock: New stock quantity (optional)
            category: New category (optional)
            description: New description (optional)
            is_active: New active status (optional)
            
        Returns:
            Updated Product domain entity
            
        Raises:
            ValueError: If validation fails
            LookupError: If product not found
        """
        if product_id <= 0:
            raise ValueError("Product ID must be greater than 0")
        
        # Get existing product
        existing_product = await self._product_repository.get_by_id(product_id)
        if not existing_product:
            raise LookupError(f"Product with ID {product_id} not found")
        
        # Update fields if provided
        new_name = name.strip() if name else existing_product.name
        new_category = category.strip() if category else existing_product.category
        new_description = description.strip() if description is not None else existing_product.description
        
        # Update value objects if provided
        new_price = Price(price) if price is not None else existing_product.price
        
        if stock is not None:
            # Calculate stock difference
            current_stock = existing_product.stock.available
            stock_difference = stock - current_stock
            
            if stock_difference < 0:
                # Reducing stock - validate business rules
                new_stock = existing_product.stock.reduce(abs(stock_difference))
            else:
                # Adding stock
                new_stock = existing_product.stock.add(stock_difference)
        else:
            new_stock = existing_product.stock
        
        # Create updated domain entity
        updated_product = Product(
            id=existing_product.id,
            name=new_name,
            price=new_price,
            stock=new_stock,
            category=new_category,
            description=new_description,
            is_active=is_active if is_active is not None else existing_product.is_active,
            created_at=existing_product.created_at,
            updated_at=existing_product.updated_at,
        )
        
        # Use repository (interface, not implementation)
        return await self._product_repository.update(updated_product)

