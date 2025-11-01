"""
Admin API Endpoints for Orders
Infrastructure layer - handles HTTP concerns only
Admin-only endpoints for order management
"""
from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from .dtos import OrderResponseDTO, UpdateOrderStatusDTO, ShippingAddressDTO, OrderItemResponseDTO
from ...application.get_orders import GetOrders
from ...application.update_order_status import UpdateOrderStatus
from ....shared.middleware.auth_middleware import get_current_admin_user
from ....users.domain.models.user import User
from ...executions import get_get_orders, get_update_order_status


router = APIRouter(prefix="/api/v1/admin/orders", tags=["Admin - Orders"])


@router.get("/", response_model=List[OrderResponseDTO])
async def admin_get_all_orders(
    admin_user: User = Depends(get_current_admin_user),
    status: Optional[str] = Query(None, description="Filter by status"),
    user_id: Optional[int] = Query(None, description="Filter by user ID"),
    get_orders_use_case: GetOrders = Depends(get_get_orders),
):
    """
    Get all orders with filters (Admin only).
    """
    try:
        filters = {}
        if status:
            filters['status'] = status
        if user_id:
            filters['user_id'] = user_id
        
        orders = await get_orders_use_case.execute(user_id=None, filters=filters if filters else None)
        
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
async def admin_update_order_status(
    order_id: int,
    status_data: UpdateOrderStatusDTO,
    admin_user: User = Depends(get_current_admin_user),
    update_order_status_use_case: UpdateOrderStatus = Depends(get_update_order_status),
):
    """
    Update order status (Admin only).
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

