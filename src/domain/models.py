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

