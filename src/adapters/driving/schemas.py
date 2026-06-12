from pydantic import BaseModel, Field
from typing import Optional

class ProductResponse(BaseModel):
    id: int
    name: str
    description: str
    price: float
    stock: int
    category: str

    class Config:
        from_attributes = True

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    description: str = Field(..., max_length=500)
    price: float = Field(..., gt=0)
    stock: int = Field(..., ge=0)
    category: str = Field(..., min_length=1, max_length=50)

class ProductUpdateStock(BaseModel):
    stock: int = Field(..., ge=0)

class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    role: str
    active: bool

    class Config:
        from_attributes = True

class UserCreate(BaseModel):
    name: str = Field(..., min_length=1, max_length=100)
    email: str = Field(..., min_length=3, max_length=150)
    role: str = Field(..., min_length=1, max_length=50)

class UserUpdateStatus(BaseModel):
    active: bool

class DocumentResponse(BaseModel):
    id: int
    title: str
    type: str
    size: str
    status: str
    author: str

    class Config:
        from_attributes = True

class DocumentCreate(BaseModel):
    title: str = Field(..., min_length=1, max_length=150)
    type: str = Field(..., min_length=1, max_length=50)
    size: str = Field(..., min_length=1, max_length=50)
    status: str = Field(..., min_length=1, max_length=50)
    author: str = Field(..., min_length=1, max_length=100)

class DocumentUpdateStatus(BaseModel):
    status: str = Field(..., min_length=1, max_length=50)


class UserAutResponse(BaseModel):
    id: int
    username: str
    password: str
    company: str
    role: str
    isspecial: bool
    special: str

    class Config:
        from_attributes = True

class UserAutCreate(BaseModel):
    username: str = Field(..., min_length=1, max_length=100)
    password: str = Field(..., min_length=1, max_length=200)
    company: str = Field(..., min_length=1, max_length=150)
    role: str = Field(..., min_length=1, max_length=50)
    isspecial: bool = False
    special: str = Field(default="", max_length=500)

class UserAutUpdate(BaseModel):
    username: str = Field(..., min_length=1, max_length=100)
    password: str = Field(..., min_length=1, max_length=200)
    company: str = Field(..., min_length=1, max_length=150)
    role: str = Field(..., min_length=1, max_length=50)
    isspecial: bool = False
    special: str = Field(default="", max_length=500)
