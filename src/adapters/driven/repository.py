from typing import List, Optional, Dict
from src.domain.models import Product
from src.domain.ports import ProductRepository

class InMemoryProductRepository(ProductRepository):
    def __init__(self):
        # Seed initial mock data for MVP
        self._products: Dict[int, Product] = {
            1: Product(1, "Angular 22 Guide", "Comprehensive guide to Angular 22 & modern web app creation", 29.99, 50, "Books"),
            2: Product(2, "FastAPI Hexagonal Course", "Learn hexagonal architecture & microservices with Python", 49.99, 100, "Education"),
            3: Product(3, "Ultra Sleek Keycaps", "Mechanical keyboard keycaps with custom color palette styling", 15.50, 25, "Hardware"),
            4: Product(4, "Developer Coffee Mug", "Ceramic mug with 'Out of Stack error' text", 12.99, 12, "Merch"),
        }
        self._next_id = 5

    def get_all(self) -> List[Product]:
        return list(self._products.values())

    def get_by_id(self, product_id: int) -> Optional[Product]:
        return self._products.get(product_id)

    def save(self, product: Product) -> Product:
        if product.id is None:
            product.id = self._next_id
            self._next_id += 1
        self._products[product.id] = product
        return product

    def delete(self, product_id: int) -> bool:
        if product_id in self._products:
            del self._products[product_id]
            return True
        return False
