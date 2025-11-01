"""
Unit tests for domain value objects
"""
import pytest
from decimal import Decimal
from src.products.domain.value_objects.price import Price
from src.products.domain.value_objects.stock import Stock
from src.users.domain.value_objects.email import Email
from src.users.domain.value_objects.password import Password
from src.orders.domain.value_objects.shipping_address import ShippingAddress


class TestPrice:
    """Tests for Price value object"""
    
    def test_create_price(self):
        """Test creating a valid price"""
        price = Price(99.99)
        assert price.value == 99.99
        assert price.decimal_value == Decimal("99.99")
    
    def test_price_cannot_be_negative(self):
        """Test that price cannot be negative"""
        with pytest.raises(ValueError, match="Price cannot be negative"):
            Price(-10)
    
    def test_price_apply_discount(self):
        """Test applying discount to price"""
        price = Price(100.0)
        discounted = price.apply_discount(20)  # 20% discount
        assert discounted.value == 80.0
    
    def test_price_add_tax(self):
        """Test adding tax to price"""
        price = Price(100.0)
        taxed = price.add_tax(10)  # 10% tax
        assert taxed.value == 110.0
    
    def test_price_equality(self):
        """Test price equality comparison"""
        price1 = Price(99.99)
        price2 = Price(99.99)
        price3 = Price(100.0)
        
        assert price1 == price2
        assert price1 != price3
    
    def test_price_arithmetic(self):
        """Test price arithmetic operations"""
        price1 = Price(50.0)
        price2 = Price(30.0)
        
        assert (price1 + price2).value == 80.0
        assert (price1 * 2).value == 100.0


class TestStock:
    """Tests for Stock value object"""
    
    def test_create_stock(self):
        """Test creating valid stock"""
        stock = Stock(10)
        assert stock.available == 10
    
    def test_stock_cannot_be_negative(self):
        """Test that stock cannot be negative"""
        with pytest.raises(ValueError, match="Stock quantity cannot be negative"):
            Stock(-5)
    
    def test_stock_reduce(self):
        """Test reducing stock"""
        stock = Stock(10)
        new_stock = stock.reduce(3)
        assert new_stock.available == 7
    
    def test_stock_reduce_insufficient(self):
        """Test reducing stock with insufficient quantity"""
        stock = Stock(5)
        with pytest.raises(ValueError, match="Insufficient stock"):
            stock.reduce(10)
    
    def test_stock_add(self):
        """Test adding stock"""
        stock = Stock(10)
        new_stock = stock.add(5)
        assert new_stock.available == 15
    
    def test_stock_is_available(self):
        """Test checking stock availability"""
        stock = Stock(10)
        assert stock.is_available(5) is True
        assert stock.is_available(15) is False
    
    def test_stock_is_out_of_stock(self):
        """Test checking if stock is out"""
        stock = Stock(0)
        assert stock.is_out_of_stock() is True
        
        stock = Stock(5)
        assert stock.is_out_of_stock() is False


class TestEmail:
    """Tests for Email value object"""
    
    def test_create_valid_email(self):
        """Test creating a valid email"""
        email = Email("test@example.com")
        assert email.value == "test@example.com"
    
    def test_email_is_lowercase(self):
        """Test that email is converted to lowercase"""
        email = Email("TEST@EXAMPLE.COM")
        assert email.value == "test@example.com"
    
    def test_email_validation(self):
        """Test email format validation"""
        with pytest.raises(ValueError, match="Invalid email format"):
            Email("invalid-email")
        
        with pytest.raises(ValueError, match="Invalid email format"):
            Email("notanemail")
    
    def test_email_cannot_be_empty(self):
        """Test that email cannot be empty"""
        with pytest.raises(ValueError, match="Email cannot be empty"):
            Email("")
    
    def test_email_equality(self):
        """Test email equality"""
        email1 = Email("test@example.com")
        email2 = Email("TEST@EXAMPLE.COM")
        assert email1 == email2  # Case insensitive


class TestPassword:
    """Tests for Password value object"""
    
    def test_create_password(self):
        """Test creating a password"""
        password = Password(plain_password="SecurePass123!")
        assert password.hashed_value is not None
        assert password.hashed_value != "SecurePass123!"  # Should be hashed
    
    def test_password_validation_length(self):
        """Test password length validation"""
        with pytest.raises(ValueError, match="at least 8 characters"):
            Password(plain_password="Short1!")
    
    def test_password_validation_uppercase(self):
        """Test password requires uppercase"""
        with pytest.raises(ValueError, match="uppercase"):
            Password(plain_password="lowercase123!")
    
    def test_password_validation_lowercase(self):
        """Test password requires lowercase"""
        with pytest.raises(ValueError, match="lowercase"):
            Password(plain_password="UPPERCASE123!")
    
    def test_password_validation_digit(self):
        """Test password requires digit"""
        with pytest.raises(ValueError, match="number"):
            Password(plain_password="NoDigitPass!")
    
    def test_password_validation_special(self):
        """Test password requires special character"""
        with pytest.raises(ValueError, match="special character"):
            Password(plain_password="NoSpecial123")
    
    def test_password_verify(self):
        """Test password verification"""
        password = Password(plain_password="SecurePass123!")
        assert password.verify("SecurePass123!") is True
        assert password.verify("WrongPassword") is False


class TestShippingAddress:
    """Tests for ShippingAddress value object"""
    
    def test_create_valid_address(self):
        """Test creating a valid shipping address"""
        address = ShippingAddress(
            street="123 Main St",
            city="New York",
            state="NY",
            zip_code="10001",
            country="United States",
        )
        assert address.street == "123 Main St"
        assert address.city == "New York"
    
    def test_address_required_fields(self):
        """Test that all required fields must be provided"""
        with pytest.raises(ValueError, match="Street address is required"):
            ShippingAddress(street="", city="NY", state="NY", zip_code="10001")
        
        with pytest.raises(ValueError, match="City is required"):
            ShippingAddress(street="123 St", city="", state="NY", zip_code="10001")
    
    def test_zip_code_validation(self):
        """Test zip code format validation"""
        with pytest.raises(ValueError, match="Zip code must be at least 5 characters"):
            ShippingAddress(
                street="123 St",
                city="NY",
                state="NY",
                zip_code="123",
                country="United States",
            )
    
    def test_address_equality(self):
        """Test address equality"""
        addr1 = ShippingAddress(
            street="123 Main St",
            city="New York",
            state="NY",
            zip_code="10001",
        )
        addr2 = ShippingAddress(
            street="123 Main St",
            city="New York",
            state="NY",
            zip_code="10001",
        )
        assert addr1 == addr2

