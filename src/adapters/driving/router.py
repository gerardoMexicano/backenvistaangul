from fastapi import APIRouter, Depends, HTTPException, status
from typing import List
from src.adapters.driven.repository import InMemoryProductRepository, InMemoryUserRepository, InMemoryDocumentRepository, InMemoryUserAutRepository
from src.application.services import ProductApplicationService, UserApplicationService, DocumentApplicationService, UserAutApplicationService
from src.adapters.driving.schemas import (
    ProductResponse, ProductCreate, ProductUpdateStock, 
    UserResponse, UserCreate, UserUpdateStatus,
    DocumentResponse, DocumentCreate, DocumentUpdateStatus,
    UserAutResponse, UserAutCreate, UserAutUpdate
)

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


user_router = APIRouter(prefix="/users", tags=["users"])

# Singleton repository for users
_user_repo = InMemoryUserRepository()

def get_user_service() -> UserApplicationService:
    return UserApplicationService(_user_repo)

@user_router.get("/", response_model=List[UserResponse])
def list_users(service: UserApplicationService = Depends(get_user_service)):
    return service.list_users()

@user_router.get("/{user_id}", response_model=UserResponse)
def get_user(user_id: int, service: UserApplicationService = Depends(get_user_service)):
    user = service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@user_router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def create_user(user_in: UserCreate, service: UserApplicationService = Depends(get_user_service)):
    return service.create_user(
        name=user_in.name,
        email=user_in.email,
        role=user_in.role
    )

@user_router.put("/{user_id}/status", response_model=UserResponse)
def update_status(user_id: int, update_in: UserUpdateStatus, service: UserApplicationService = Depends(get_user_service)):
    user = service.update_user_status(user_id, update_in.active)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user

@user_router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_user(user_id: int, service: UserApplicationService = Depends(get_user_service)):
    success = service.remove_user(user_id)
    if not success:
        raise HTTPException(status_code=404, detail="User not found")


document_router = APIRouter(prefix="/documents", tags=["documents"])

# Singleton repository for documents
_doc_repo = InMemoryDocumentRepository()

def get_doc_service() -> DocumentApplicationService:
    return DocumentApplicationService(_doc_repo)

@document_router.get("/", response_model=List[DocumentResponse])
def list_documents(service: DocumentApplicationService = Depends(get_doc_service)):
    return service.list_documents()

@document_router.get("/{doc_id}", response_model=DocumentResponse)
def get_document(doc_id: int, service: DocumentApplicationService = Depends(get_doc_service)):
    doc = service.get_document(doc_id)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc

@document_router.post("/", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
def create_document(doc_in: DocumentCreate, service: DocumentApplicationService = Depends(get_doc_service)):
    return service.create_document(
        title=doc_in.title,
        type=doc_in.type,
        size=doc_in.size,
        status=doc_in.status,
        author=doc_in.author
    )

@document_router.put("/{doc_id}/status", response_model=DocumentResponse)
def update_document_status(doc_id: int, update_in: DocumentUpdateStatus, service: DocumentApplicationService = Depends(get_doc_service)):
    doc = service.update_document_status(doc_id, update_in.status)
    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")
    return doc

@document_router.delete("/{doc_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_document(doc_id: int, service: DocumentApplicationService = Depends(get_doc_service)):
    success = service.remove_document(doc_id)
    if not success:
        raise HTTPException(status_code=404, detail="Document not found")


userauts_router = APIRouter(prefix="/usuariosaut", tags=["usuariosaut"])

# Singleton repository for useraut
_useraut_repo = InMemoryUserAutRepository()

def get_useraut_service() -> UserAutApplicationService:
    return UserAutApplicationService(_useraut_repo)

@userauts_router.get("/", response_model=List[UserAutResponse])
def list_userauts(service: UserAutApplicationService = Depends(get_useraut_service)):
    return service.list_users()

@userauts_router.get("/{user_id}", response_model=UserAutResponse)
def get_useraut(user_id: int, service: UserAutApplicationService = Depends(get_useraut_service)):
    user = service.get_user(user_id)
    if not user:
        raise HTTPException(status_code=404, detail="UserAut not found")
    return user

@userauts_router.post("/", response_model=UserAutResponse, status_code=status.HTTP_201_CREATED)
def create_useraut(user_in: UserAutCreate, service: UserAutApplicationService = Depends(get_useraut_service)):
    return service.create_user(
        username=user_in.username,
        password=user_in.password,
        company=user_in.company,
        role=user_in.role,
        isspecial=user_in.isspecial,
        special=user_in.special
    )

@userauts_router.put("/{user_id}", response_model=UserAutResponse)
def update_useraut(user_id: int, user_in: UserAutUpdate, service: UserAutApplicationService = Depends(get_useraut_service)):
    user = service.update_user(
        user_id=user_id,
        username=user_in.username,
        password=user_in.password,
        company=user_in.company,
        role=user_in.role,
        isspecial=user_in.isspecial,
        special=user_in.special
    )
    if not user:
        raise HTTPException(status_code=404, detail="UserAut not found")
    return user

@userauts_router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_useraut(user_id: int, service: UserAutApplicationService = Depends(get_useraut_service)):
    success = service.remove_user(user_id)
    if not success:
        raise HTTPException(status_code=404, detail="UserAut not found")
