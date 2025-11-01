"""
Integration tests for ProductRepository
"""
import pytest
from src.products.infrastructure.db.repositories.product_repository import ProductRepository
from src.products.domain.models.product import Product
from src.products.domain.value_objects.price import Price
from src.products.domain.value_objects.stock import Stock


@pytest.mark.integration
class TestProductRepository:
    """Tests for ProductRepository implementation"""
    
    @pytest.mark.asyncio
    async def test_create_product(self, temp_db):
        """Test creating a product in database"""
        repo = ProductRepository(db_path=temp_db)
        
        product = Product(
            id=None,
            name="Test Product",
            price=Price(99.99),
            stock=Stock(10),
            category="Electronics",
            description="Test description",
        )
        
        created = await repo.create(product)
        
        assert created.id is not None
        assert created.name == "Test Product"
        assert created.price.value == 99.99
    
    @pytest.mark.asyncio
    async def test_get_product_by_id(self, temp_db):
        """Test retrieving a product by ID"""
        repo = ProductRepository(db_path=temp_db)
        
        # Create product
        product = Product(
            id=None,
            name="Test Product",
            price=Price(99.99),
            stock=Stock(10),
            category="Electronics",
        )
        created = await repo.create(product)
        
        # Retrieve product
        retrieved = await repo.get_by_id(created.id)
        
        assert retrieved is not None
        assert retrieved.id == created.id
        assert retrieved.name == "Test Product"
    
    @pytest.mark.asyncio
    async def test_get_product_not_found(self, temp_db):
        """Test retrieving non-existent product"""
        repo = ProductRepository(db_path=temp_db)
        
        result = await repo.get_by_id(999)
        assert result is None
    
    @pytest.mark.asyncio
    async def test_get_all_products(self, temp_db):
        """Test retrieving all products"""
        repo = ProductRepository(db_path=temp_db)
        
        # Create multiple products
        for i in range(3):
            product = Product(
                id=None,
                name=f"Product {i}",
                price=Price(10.0 * (i + 1)),
                stock=Stock(10),
                category="Electronics",
            )
            await repo.create(product)
        
        # Retrieve all products
        products = await repo.get_all()
        
        assert len(products) == 3
    
    @pytest.mark.asyncio
    async def test_get_all_products_with_filters(self, temp_db):
        """Test retrieving products with filters"""
        repo = ProductRepository(db_path=temp_db)
        
        # Create products in different categories
        product1 = Product(
            id=None,
            name="Electronics Product",
            price=Price(100.0),
            stock=Stock(10),
            category="Electronics",
        )
        product2 = Product(
            id=None,
            name="Books Product",
            price=Price(50.0),
            stock=Stock(10),
            category="Books",
        )
        await repo.create(product1)
        await repo.create(product2)
        
        # Filter by category
        electronics = await repo.get_all({"category": "Electronics"})
        assert len(electronics) == 1
        assert electronics[0].category == "Electronics"
        
        # Filter by price range
        expensive = await repo.get_all({"min_price": 75.0})
        assert len(expensive) == 1
        assert expensive[0].price.value >= 75.0
    
    @pytest.mark.asyncio
    async def test_update_product(self, temp_db):
        """Test updating a product"""
        repo = ProductRepository(db_path=temp_db)
        
        # Create product
        product = Product(
            id=None,
            name="Original Name",
            price=Price(99.99),
            stock=Stock(10),
            category="Electronics",
        )
        created = await repo.create(product)
        
        # Update product
        created.update_price(Price(149.99))
        updated = await repo.update(created)
        
        assert updated.price.value == 149.99
    
    @pytest.mark.asyncio
    async def test_delete_product(self, temp_db):
        """Test soft deleting a product"""
        repo = ProductRepository(db_path=temp_db)
        
        # Create product
        product = Product(
            id=None,
            name="Test Product",
            price=Price(99.99),
            stock=Stock(10),
            category="Electronics",
        )
        created = await repo.create(product)
        
        # Delete product
        deleted = await repo.delete(created.id)
        assert deleted is True
        
        # Verify product is soft deleted
        all_products = await repo.get_all()
        assert len(all_products) == 0  # Active products only

