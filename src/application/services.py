from typing import List, Optional
from src.domain.models import Product
from src.domain.ports import ProductRepository

class ProductApplicationService:
    def __init__(self, repository: ProductRepository):
        self._repository = repository

    def list_products(self) -> List[Product]:
        return self._repository.get_all()

    def get_product(self, product_id: int) -> Optional[Product]:
        return self._repository.get_by_id(product_id)

    def create_product(self, name: str, description: str, price: float, stock: int, category: str) -> Product:
        product = Product(
            id=None,
            name=name,
            description=description,
            price=price,
            stock=stock,
            category=category
        )
        return self._repository.save(product)

    def update_product_stock(self, product_id: int, new_stock: int) -> Optional[Product]:
        product = self._repository.get_by_id(product_id)
        if not product:
            return None
        product.update_stock(new_stock)
        return self._repository.save(product)

    def remove_product(self, product_id: int) -> bool:
        return self._repository.delete(product_id)
