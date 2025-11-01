"""
Unit tests for CreateProduct use case
"""
import pytest
from unittest.mock import AsyncMock, MagicMock
from src.products.application.create_product import CreateProduct
from src.products.domain.models.product import Product
from src.products.domain.value_objects.price import Price
from src.products.domain.value_objects.stock import Stock
from src.products.domain.interfaces.repositories import IProductRepository


@pytest.mark.application
class TestCreateProduct:
    """Tests for CreateProduct use case"""
    
    @pytest.fixture
    def mock_repository(self):
        """Create a mock product repository"""
        repo = AsyncMock(spec=IProductRepository)
        return repo
    
    @pytest.fixture
    def create_product_use_case(self, mock_repository):
        """Create CreateProduct use case instance"""
        return CreateProduct(product_repository=mock_repository)
    
    @pytest.mark.asyncio
    async def test_create_product_success(self, create_product_use_case, mock_repository):
        """Test successful product creation"""
        # Setup mock
        created_product = Product(
            id=1,
            name="Test Product",
            price=Price(99.99),
            stock=Stock(10),
            category="Electronics",
        )
        mock_repository.create.return_value = created_product
        
        # Execute use case
        result = await create_product_use_case.execute(
            name="Test Product",
            price=99.99,
            stock=10,
            category="Electronics",
            description="Test description",
        )
        
        # Assertions
        assert result.id == 1
        assert result.name == "Test Product"
        assert mock_repository.create.called
        call_args = mock_repository.create.call_args[0][0]
        assert call_args.name == "Test Product"
        assert call_args.price.value == 99.99
    
    @pytest.mark.asyncio
    async def test_create_product_name_required(self, create_product_use_case):
        """Test that product name is required"""
        with pytest.raises(ValueError, match="Product name is required"):
            await create_product_use_case.execute(
                name="",
                price=99.99,
                stock=10,
                category="Electronics",
            )
    
    @pytest.mark.asyncio
    async def test_create_product_category_required(self, create_product_use_case):
        """Test that product category is required"""
        with pytest.raises(ValueError, match="Product category is required"):
            await create_product_use_case.execute(
                name="Test Product",
                price=99.99,
                stock=10,
                category="",
            )
    
    @pytest.mark.asyncio
    async def test_create_product_invalid_price(self, create_product_use_case):
        """Test that invalid price raises error"""
        with pytest.raises(ValueError, match="Invalid product data"):
            await create_product_use_case.execute(
                name="Test Product",
                price=-10,  # Invalid: negative price
                stock=10,
                category="Electronics",
            )
    
    @pytest.mark.asyncio
    async def test_create_product_invalid_stock(self, create_product_use_case):
        """Test that invalid stock raises error"""
        with pytest.raises(ValueError, match="Invalid product data"):
            await create_product_use_case.execute(
                name="Test Product",
                price=99.99,
                stock=-5,  # Invalid: negative stock
                category="Electronics",
            )

