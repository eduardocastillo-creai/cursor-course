"""
Products API Endpoints
Infrastructure layer - handles HTTP concerns only
"""
from fastapi import APIRouter, HTTPException, Depends, Query
from typing import List, Optional
from .dtos import ProductCreateDTO, ProductUpdateDTO, ProductResponseDTO, ProductListResponseDTO
from ...application.create_product import CreateProduct
from ...application.get_product import GetProduct
from ...application.get_products import GetProducts
from ...application.update_product import UpdateProduct
from ...application.delete_product import DeleteProduct
from ...executions import (
    get_create_product,
    get_get_product,
    get_get_products,
    get_update_product,
    get_delete_product,
)


router = APIRouter(prefix="/api/v1/products", tags=["Products"])


@router.get("/", response_model=ProductListResponseDTO)
async def get_products(
    category: Optional[str] = Query(None, description="Filter by category"),
    min_price: Optional[float] = Query(None, ge=0, description="Minimum price"),
    max_price: Optional[float] = Query(None, ge=0, description="Maximum price"),
    search: Optional[str] = Query(None, description="Search in product name"),
    get_all_products: GetProducts = Depends(get_get_products),
):
    """
    Get all products with optional filters.
    
    This endpoint handles HTTP concerns only.
    Business logic is in the use case.
    """
    try:
        # Build filters from query parameters
        filters = {}
        if category:
            filters['category'] = category
        if min_price is not None:
            filters['min_price'] = min_price
        if max_price is not None:
            filters['max_price'] = max_price
        if search:
            filters['search'] = search
        
        # Execute use case (no direct database access)
        products = await get_all_products.execute(filters if filters else None)
        
        # Convert domain entities to DTOs
        product_dtos = [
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
        
        return ProductListResponseDTO(
            products=product_dtos,
            total=len(product_dtos),
        )
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Internal server error: {str(e)}")


@router.get("/{product_id}", response_model=ProductResponseDTO)
async def get_product(
    product_id: int,
    get_product_use_case: GetProduct = Depends(get_get_product),
):
    """
    Get a single product by ID.
    
    This endpoint handles HTTP concerns only.
    Business logic is in the use case.
    """
    try:
        product = await get_product_use_case.execute(product_id)
        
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


@router.post("/", response_model=ProductResponseDTO, status_code=201)
async def create_product(
    product_data: ProductCreateDTO,
    create_product_use_case: CreateProduct = Depends(get_create_product),
):
    """
    Create a new product.
    
    This endpoint handles HTTP concerns only.
    Business logic is in the use case.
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


@router.put("/{product_id}", response_model=ProductResponseDTO)
async def update_product(
    product_id: int,
    product_data: ProductUpdateDTO,
    update_product_use_case: UpdateProduct = Depends(get_update_product),
):
    """
    Update an existing product.
    
    This endpoint handles HTTP concerns only.
    Business logic is in the use case.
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
async def delete_product(
    product_id: int,
    delete_product_use_case: DeleteProduct = Depends(get_delete_product),
):
    """
    Delete a product (soft delete).
    
    This endpoint handles HTTP concerns only.
    Business logic is in the use case.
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

