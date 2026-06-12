from dataclasses import dataclass
from typing import Optional

@dataclass
class Product:
    id: Optional[int]
    name: str
    description: str
    price: float
    stock: int
    category: str

    def update_stock(self, new_stock: int) -> None:
        if new_stock < 0:
            raise ValueError("Stock cannot be negative")
        self.stock = new_stock

@dataclass
class User:
    id: Optional[int]
    name: str
    email: str
    role: str
    active: bool = True


@dataclass
class UserAut:
    id: Optional[int]
    username: str
    password: str
    company: str
    role: str
    isspecial: bool
    special: str


@dataclass
class Document:
    id: Optional[int]
    title: str
    type: str
    size: str
    status: str
    author: str

    def update_status(self, new_status: str) -> None:
        self.status = new_status


