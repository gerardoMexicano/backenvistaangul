from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from src.adapters.driven.repository import InMemoryProductRepository
from src.application.services import ProductApplicationService
from src.adapters.driving.schemas import ProductResponse, ProductCreate, ProductUpdateStock

router = APIRouter(prefix="/products", tags=["products"])

# Singleton repository for in-memory data persistence in MVP
_repo = InMemoryProductRepository()

def get_service() -> ProductApplicationService:
    return ProductApplicationService(_repo)

@router.get("/", response_model=List[ProductResponse])
def list_products(service: ProductApplicationService = Depends(get_service)):
    return service.list_products()

@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, service: ProductApplicationService = Depends(get_service)):
    product = service.get_product(product_id)
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(product_in: ProductCreate, service: ProductApplicationService = Depends(get_service)):
    return service.create_product(
        name=product_in.name,
        description=product_in.description,
        price=product_in.price,
        stock=product_in.stock,
        category=product_in.category
    )

@router.put("/{product_id}/stock", response_model=ProductResponse)
def update_stock(product_id: int, update_in: ProductUpdateStock, service: ProductApplicationService = Depends(get_service)):
    try:
        product = service.update_product_stock(product_id, update_in.stock)
        if not product:
            raise HTTPException(status_code=404, detail="Product not found")
        return product
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: int, service: ProductApplicationService = Depends(get_service)):
    success = service.remove_product(product_id)
    if not success:
        raise HTTPException(status_code=404, detail="Product not found")
