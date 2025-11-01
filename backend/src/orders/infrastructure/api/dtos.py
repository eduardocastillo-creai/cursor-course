"""
DTOs (Data Transfer Objects) for Orders API
Used for request/response serialization at API boundaries
"""
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime


class ShippingAddressDTO(BaseModel):
    """DTO for shipping address"""
    street: str = Field(..., min_length=1, description="Street address")
    city: str = Field(..., min_length=1, description="City")
    state: str = Field(..., min_length=1, description="State/Province")
    zip_code: str = Field(..., min_length=5, description="Zip/Postal code")
    country: str = Field(default="United States", description="Country")


class OrderItemDTO(BaseModel):
    """DTO for order item"""
    product_id: int = Field(..., gt=0, description="Product ID")
    quantity: int = Field(..., gt=0, description="Quantity")


class OrderItemResponseDTO(BaseModel):
    """DTO for order item response"""
    id: Optional[int] = None
    product_id: int
    product_name: str
    quantity: int
    unit_price: float
    total_price: float
    product_image_url: Optional[str] = None


class CreateOrderDTO(BaseModel):
    """DTO for creating an order"""
    items: List[OrderItemDTO] = Field(..., min_items=1, description="Order items")
    shipping_address: ShippingAddressDTO = Field(..., description="Shipping address")
    payment_method: str = Field(..., min_length=1, description="Payment method")
    
    class Config:
        schema_extra = {
            "example": {
                "items": [
                    {"product_id": 1, "quantity": 2},
                    {"product_id": 3, "quantity": 1}
                ],
                "shipping_address": {
                    "street": "123 Main St",
                    "city": "New York",
                    "state": "NY",
                    "zip_code": "10001",
                    "country": "United States"
                },
                "payment_method": "credit_card"
            }
        }


class OrderResponseDTO(BaseModel):
    """DTO for order response"""
    id: int
    user_id: int
    items: List[OrderItemResponseDTO]
    subtotal: float
    tax_amount: float
    shipping_amount: float
    total_amount: float
    status: str
    shipping_address: ShippingAddressDTO
    payment_method: str
    tracking_number: Optional[str] = None
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
        json_encoders = {
            datetime: lambda v: v.isoformat() if v else None
        }


class UpdateOrderStatusDTO(BaseModel):
    """DTO for updating order status"""
    status: str = Field(..., description="New order status")
    tracking_number: Optional[str] = Field(None, description="Tracking number (required for shipped status)")

