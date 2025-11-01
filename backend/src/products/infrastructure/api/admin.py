"""
Admin API Endpoints for Products
Infrastructure layer - handles HTTP concerns only
Admin-only endpoints for product management
"""
from fastapi import APIRouter, HTTPException, Depends
from typing import List
from .dtos import ProductResponseDTO, CreateProductDTO, UpdateProductDTO
from ...application.create_product import CreateProduct
from ...application.get_products import GetProducts
from ...application.update_product import UpdateProduct
from ...application.delete_product import DeleteProduct
from ....shared.middleware.auth_middleware import get_current_admin_user
from ....users.domain.models.user import User
from ...executions import (
    get_create_product,
    get_get_products,
    get_update_product,
    get_delete_product,
)


router = APIRouter(prefix="/api/v1/admin/products", tags=["Admin - Products"])


@router.post("/", response_model=ProductResponseDTO, status_code=201)
async def admin_create_product(
    product_data: CreateProductDTO,
    admin_user: User = Depends(get_current_admin_user),
    create_product_use_case: CreateProduct = Depends(get_create_product),
):
    """
    Create a new product (Admin only).
    """
    try:
        product = await create_product_use_case.execute(
            name=product_data.name,
            price=product_data.price,
            stock=product_data.stock,
            category=product_data.category,
            description=product_data.description,
        )
        
        return ProductResponseDTO(
            id=product.id,
            name=product.name,
            price=product.price.value,
            stock=product.stock.available,
            category=product.category,
            description=product.description,
            is_active=product.is_active,
            created_at=product.created_at,
            updated_at=product.updated_at,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/", response_model=List[ProductResponseDTO])
async def admin_get_all_products(
    admin_user: User = Depends(get_current_admin_user),
    get_products_use_case: GetProducts = Depends(get_get_products),
):
    """
    Get all products including inactive ones (Admin only).
    """
    try:
        products = await get_products_use_case.execute(filters={"is_active": None})  # Get all
        
        return [
            ProductResponseDTO(
                id=p.id,
                name=p.name,
                price=p.price.value,
                stock=p.stock.available,
                category=p.category,
                description=p.description,
                is_active=p.is_active,
                created_at=p.created_at,
                updated_at=p.updated_at,
            )
            for p in products
        ]
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.put("/{product_id}", response_model=ProductResponseDTO)
async def admin_update_product(
    product_id: int,
    product_data: UpdateProductDTO,
    admin_user: User = Depends(get_current_admin_user),
    update_product_use_case: UpdateProduct = Depends(get_update_product),
):
    """
    Update any product (Admin only).
    """
    try:
        product = await update_product_use_case.execute(
            product_id=product_id,
            name=product_data.name,
            price=product_data.price,
            stock=product_data.stock,
            category=product_data.category,
            description=product_data.description,
            is_active=product_data.is_active,
        )
        
        return ProductResponseDTO(
            id=product.id,
            name=product.name,
            price=product.price.value,
            stock=product.stock.available,
            category=product.category,
            description=product.description,
            is_active=product.is_active,
            created_at=product.created_at,
            updated_at=product.updated_at,
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except LookupError as e:
        raise HTTPException(status_code=404, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.delete("/{product_id}", status_code=204)
async def admin_delete_product(
    product_id: int,
    admin_user: User = Depends(get_current_admin_user),
    delete_product_use_case: DeleteProduct = Depends(get_delete_product),
):
    """
    Delete a product (Admin only).
    """
    try:
        deleted = await delete_product_use_case.execute(product_id)
        
        if not deleted:
            raise HTTPException(status_code=404, detail=f"Product with ID {product_id} not found")
        
        return None
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")

