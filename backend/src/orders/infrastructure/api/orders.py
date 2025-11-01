"""
Orders API Endpoints
Infrastructure layer - handles HTTP concerns only
"""
from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from .dtos import (
    CreateOrderDTO,
    OrderResponseDTO,
    UpdateOrderStatusDTO,
    ShippingAddressDTO,
    OrderItemResponseDTO,
)
from ...application.create_order import CreateOrder
from ...application.get_order import GetOrder
from ...application.get_orders import GetOrders
from ...application.update_order_status import UpdateOrderStatus
from ....shared.middleware.auth_middleware import get_current_user, get_current_admin_user
from ....users.domain.models.user import User
from ...executions import (
    get_create_order,
    get_get_order,
    get_get_orders,
    get_update_order_status,
)


router = APIRouter(prefix="/api/v1/orders", tags=["Orders"])


@router.post("/", response_model=OrderResponseDTO, status_code=201)
async def create_order(
    order_data: CreateOrderDTO,
    current_user: User = Depends(get_current_user),
    create_order_use_case: CreateOrder = Depends(get_create_order),
):
    """
    Create a new order.
    
    This endpoint handles HTTP concerns only.
    Business logic is in the use case.
    
    TODO: Extract user_id from JWT token instead of query parameter
    """
    try:
        order = await create_order_use_case.execute(
            user_id=current_user.id,
            items=[{"product_id": item.product_id, "quantity": item.quantity} for item in order_data.items],
            shipping_address={
                "street": order_data.shipping_address.street,
                "city": order_data.shipping_address.city,
                "state": order_data.shipping_address.state,
                "zip_code": order_data.shipping_address.zip_code,
                "country": order_data.shipping_address.country,
            },
            payment_method=order_data.payment_method,
        )
        
        return OrderResponseDTO(
            id=order.id,
            user_id=order.user_id,
            items=[
                OrderItemResponseDTO(
                    id=item.id,
                    product_id=item.product_id,
                    product_name=item.product_name,
                    quantity=item.quantity,
                    unit_price=item.unit_price.value,
                    total_price=item.calculate_total().value,
                    product_image_url=item.product_image_url,
                )
                for item in order.items
            ],
            subtotal=order.subtotal.value,
            tax_amount=order.tax_amount.value,
            shipping_amount=order.shipping_amount.value,
            total_amount=order.total_amount.value,
            status=order.status.value,
            shipping_address=ShippingAddressDTO(
                street=order.shipping_address.street,
                city=order.shipping_address.city,
                state=order.shipping_address.state,
                zip_code=order.shipping_address.zip_code,
                country=order.shipping_address.country,
            ),
            payment_method=order.payment_method,
            tracking_number=order.tracking_number,
            created_at=order.created_at,
            updated_at=order.updated_at,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except LookupError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/{order_id}", response_model=OrderResponseDTO)
async def get_order(
    order_id: int,
    current_user: User = Depends(get_current_user),
    get_order_use_case: GetOrder = Depends(get_get_order),
):
    """
    Get a single order by ID.
    
    This endpoint handles HTTP concerns only.
    Business logic is in the use case.
    """
    try:
        order = await get_order_use_case.execute(order_id, current_user.id)
        
        return OrderResponseDTO(
            id=order.id,
            user_id=order.user_id,
            items=[
                OrderItemResponseDTO(
                    id=item.id,
                    product_id=item.product_id,
                    product_name=item.product_name,
                    quantity=item.quantity,
                    unit_price=item.unit_price.value,
                    total_price=item.calculate_total().value,
                    product_image_url=item.product_image_url,
                )
                for item in order.items
            ],
            subtotal=order.subtotal.value,
            tax_amount=order.tax_amount.value,
            shipping_amount=order.shipping_amount.value,
            total_amount=order.total_amount.value,
            status=order.status.value,
            shipping_address=ShippingAddressDTO(
                street=order.shipping_address.street,
                city=order.shipping_address.city,
                state=order.shipping_address.state,
                zip_code=order.shipping_address.zip_code,
                country=order.shipping_address.country,
            ),
            payment_method=order.payment_method,
            tracking_number=order.tracking_number,
            created_at=order.created_at,
            updated_at=order.updated_at,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except LookupError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except PermissionError as e:
        raise HTTPException(status_code=403, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/", response_model=List[OrderResponseDTO])
async def get_orders(
    current_user: User = Depends(get_current_user),
    status: Optional[str] = Query(None, description="Filter by status"),
    get_orders_use_case: GetOrders = Depends(get_get_orders),
):
    """
    Get orders (user's orders if user_id provided, all orders for admin).
    
    This endpoint handles HTTP concerns only.
    Business logic is in the use case.
    """
    try:
        filters = {}
        if status:
            filters['status'] = status
        
        # If user is admin, they can see all orders; otherwise only their own
        user_id = None if current_user.is_admin else current_user.id
        orders = await get_orders_use_case.execute(user_id=user_id, filters=filters if filters else None)
        
        return [
            OrderResponseDTO(
                id=order.id,
                user_id=order.user_id,
                items=[
                    OrderItemResponseDTO(
                        id=item.id,
                        product_id=item.product_id,
                        product_name=item.product_name,
                        quantity=item.quantity,
                        unit_price=item.unit_price.value,
                        total_price=item.calculate_total().value,
                        product_image_url=item.product_image_url,
                    )
                    for item in order.items
                ],
                subtotal=order.subtotal.value,
                tax_amount=order.tax_amount.value,
                shipping_amount=order.shipping_amount.value,
                total_amount=order.total_amount.value,
                status=order.status.value,
                shipping_address=ShippingAddressDTO(
                    street=order.shipping_address.street,
                    city=order.shipping_address.city,
                    state=order.shipping_address.state,
                    zip_code=order.shipping_address.zip_code,
                    country=order.shipping_address.country,
                ),
                payment_method=order.payment_method,
                tracking_number=order.tracking_number,
                created_at=order.created_at,
                updated_at=order.updated_at,
            )
            for order in orders
        ]
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.patch("/{order_id}/status", response_model=OrderResponseDTO)
async def update_order_status(
    order_id: int,
    status_data: UpdateOrderStatusDTO,
    admin_user: User = Depends(get_current_admin_user),  # Only admins can update order status
    update_order_status_use_case: UpdateOrderStatus = Depends(get_update_order_status),
):
    """
    Update order status (workflow transitions).
    
    This endpoint handles HTTP concerns only.
    Business logic is in the use case.
    """
    try:
        order = await update_order_status_use_case.execute(
            order_id=order_id,
            new_status=status_data.status,
            tracking_number=status_data.tracking_number,
        )
        
        return OrderResponseDTO(
            id=order.id,
            user_id=order.user_id,
            items=[
                OrderItemResponseDTO(
                    id=item.id,
                    product_id=item.product_id,
                    product_name=item.product_name,
                    quantity=item.quantity,
                    unit_price=item.unit_price.value,
                    total_price=item.calculate_total().value,
                    product_image_url=item.product_image_url,
                )
                for item in order.items
            ],
            subtotal=order.subtotal.value,
            tax_amount=order.tax_amount.value,
            shipping_amount=order.shipping_amount.value,
            total_amount=order.total_amount.value,
            status=order.status.value,
            shipping_address=ShippingAddressDTO(
                street=order.shipping_address.street,
                city=order.shipping_address.city,
                state=order.shipping_address.state,
                zip_code=order.shipping_address.zip_code,
                country=order.shipping_address.country,
            ),
            payment_method=order.payment_method,
            tracking_number=order.tracking_number,
            created_at=order.created_at,
            updated_at=order.updated_at,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except LookupError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

