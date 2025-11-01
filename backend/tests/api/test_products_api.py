"""
API integration tests for Products endpoints
"""
import pytest
from fastapi.testclient import TestClient
from main import app


@pytest.mark.e2e
class TestProductsAPI:
    """Tests for Products API endpoints"""
    
    @pytest.fixture
    def client(self):
        """Create test client"""
        return TestClient(app)
    
    def test_get_products(self, client):
        """Test GET /api/v1/products"""
        response = client.get("/api/v1/products")
        assert response.status_code == 200
        data = response.json()
        assert "products" in data
        assert "total" in data
    
    def test_get_product_by_id(self, client):
        """Test GET /api/v1/products/{id}"""
        # First create a product
        create_response = client.post(
            "/api/v1/products",
            json={
                "name": "API Test Product",
                "price": 99.99,
                "stock": 10,
                "category": "Electronics",
                "description": "Test product",
            },
        )
        
        if create_response.status_code == 201:
            # Get the created product
            product_data = create_response.json()
            product_id = product_data["id"]
            
            # Retrieve product
            get_response = client.get(f"/api/v1/products/{product_id}")
            assert get_response.status_code == 200
            data = get_response.json()
            assert data["name"] == "API Test Product"
    
    def test_create_product(self, client):
        """Test POST /api/v1/products"""
        response = client.post(
            "/api/v1/products",
            json={
                "name": "New Product",
                "price": 149.99,
                "stock": 20,
                "category": "Electronics",
                "description": "New product description",
            },
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["name"] == "New Product"
        assert data["price"] == 149.99
    
    def test_create_product_validation(self, client):
        """Test product creation validation"""
        # Missing required fields
        response = client.post(
            "/api/v1/products",
            json={
                "name": "",  # Empty name
                "price": 99.99,
                "stock": 10,
                "category": "Electronics",
            },
        )
        assert response.status_code == 400
    
    def test_update_product(self, client):
        """Test PUT /api/v1/products/{id}"""
        # First create a product
        create_response = client.post(
            "/api/v1/products",
            json={
                "name": "Product to Update",
                "price": 99.99,
                "stock": 10,
                "category": "Electronics",
            },
        )
        
        if create_response.status_code == 201:
            product_id = create_response.json()["id"]
            
            # Update product
            update_response = client.put(
                f"/api/v1/products/{product_id}",
                json={
                    "name": "Updated Product Name",
                    "price": 199.99,
                },
            )
            
            assert update_response.status_code == 200
            data = update_response.json()
            assert data["name"] == "Updated Product Name"
            assert data["price"] == 199.99
    
    def test_delete_product(self, client):
        """Test DELETE /api/v1/products/{id}"""
        # First create a product
        create_response = client.post(
            "/api/v1/products",
            json={
                "name": "Product to Delete",
                "price": 99.99,
                "stock": 10,
                "category": "Electronics",
            },
        )
        
        if create_response.status_code == 201:
            product_id = create_response.json()["id"]
            
            # Delete product
            delete_response = client.delete(f"/api/v1/products/{product_id}")
            assert delete_response.status_code == 204
            
            # Verify product is deleted
            get_response = client.get(f"/api/v1/products/{product_id}")
            assert get_response.status_code == 404

