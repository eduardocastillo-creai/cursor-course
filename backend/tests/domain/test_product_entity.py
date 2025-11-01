"""
Unit tests for Product domain entity
"""
import pytest
from src.products.domain.models.product import Product
from src.products.domain.value_objects.price import Price
from src.products.domain.value_objects.stock import Stock


@pytest.mark.domain
class TestProduct:
    """Tests for Product domain entity"""
    
    def test_create_product(self):
        """Test creating a valid product"""
        product = Product(
            id=None,
            name="Test Product",
            price=Price(99.99),
            stock=Stock(10),
            category="Electronics",
        )
        
        assert product.name == "Test Product"
        assert product.price.value == 99.99
        assert product.stock.available == 10
        assert product.category == "Electronics"
        assert product.is_active is True
    
    def test_product_name_required(self):
        """Test that product name is required"""
        with pytest.raises(ValueError, match="Product name is required"):
            Product(
                id=None,
                name="",
                price=Price(99.99),
                stock=Stock(10),
                category="Electronics",
            )
    
    def test_product_category_required(self):
        """Test that product category is required"""
        with pytest.raises(ValueError, match="Product category is required"):
            Product(
                id=None,
                name="Test Product",
                price=Price(99.99),
                stock=Stock(10),
                category="",
            )
    
    def test_product_apply_discount(self):
        """Test applying discount to product"""
        product = Product(
            id=1,
            name="Test Product",
            price=Price(100.0),
            stock=Stock(10),
            category="Electronics",
        )
        
        product.apply_discount(20)  # 20% discount
        assert product.price.value == 80.0
    
    def test_product_reduce_stock(self):
        """Test reducing product stock"""
        product = Product(
            id=1,
            name="Test Product",
            price=Price(99.99),
            stock=Stock(10),
            category="Electronics",
        )
        
        product.reduce_stock(3)
        assert product.stock.available == 7
    
    def test_product_reduce_stock_insufficient(self):
        """Test reducing stock with insufficient quantity"""
        product = Product(
            id=1,
            name="Test Product",
            price=Price(99.99),
            stock=Stock(5),
            category="Electronics",
        )
        
        with pytest.raises(ValueError, match="Insufficient stock"):
            product.reduce_stock(10)
    
    def test_product_can_be_purchased(self):
        """Test checking if product can be purchased"""
        product = Product(
            id=1,
            name="Test Product",
            price=Price(99.99),
            stock=Stock(10),
            category="Electronics",
        )
        
        assert product.can_be_purchased(5) is True
        assert product.can_be_purchased(15) is False
        
        # Deactivated product cannot be purchased
        product.deactivate()
        assert product.can_be_purchased(5) is False
    
    def test_product_calculate_total_price(self):
        """Test calculating total price for quantity"""
        product = Product(
            id=1,
            name="Test Product",
            price=Price(10.0),
            stock=Stock(10),
            category="Electronics",
        )
        
        total = product.calculate_total_price(3)
        assert total.value == 30.0
    
    def test_product_deactivate(self):
        """Test deactivating a product"""
        product = Product(
            id=1,
            name="Test Product",
            price=Price(99.99),
            stock=Stock(10),
            category="Electronics",
        )
        
        product.deactivate()
        assert product.is_active is False
    
    def test_product_activate(self):
        """Test activating a product"""
        product = Product(
            id=1,
            name="Test Product",
            price=Price(99.99),
            stock=Stock(10),
            category="Electronics",
            is_active=False,
        )
        
        product.activate()
        assert product.is_active is True

