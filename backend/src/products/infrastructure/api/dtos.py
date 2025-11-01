"""
DTOs (Data Transfer Objects) for Products API
Used for request/response serialization at API boundaries
"""
from pydantic import BaseModel, Field
from typing import Optional
from datetime import datetime


class ProductCreateDTO(BaseModel):
    """DTO for creating a product"""
    name: str = Field(..., min_length=1, max_length=255, description="Product name")
    price: float = Field(..., gt=0, description="Product price")
    stock: int = Field(..., ge=0, description="Initial stock quantity")
    category: str = Field(..., min_length=1, description="Product category")
    description: Optional[str] = Field(None, max_length=1000, description="Product description")
    
    class Config:
        schema_extra = {
            "example": {
                "name": "Smartphone XYZ Pro",
                "price": 899.99,
                "stock": 25,
                "category": "Electronics",
                "description": "Latest smartphone with AI features"
            }
        }


class ProductUpdateDTO(BaseModel):
    """DTO for updating a product"""
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    price: Optional[float] = Field(None, gt=0)
    stock: Optional[int] = Field(None, ge=0)
    category: Optional[str] = Field(None, min_length=1)
    description: Optional[str] = Field(None, max_length=1000)
    is_active: Optional[bool] = None


class ProductResponseDTO(BaseModel):
    """DTO for product response"""
    id: int
    name: str
    price: float
    stock: int
    category: str
    description: Optional[str]
    is_active: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }


class ProductListResponseDTO(BaseModel):
    """DTO for product list response"""
    products: list[ProductResponseDTO]
    total: int

