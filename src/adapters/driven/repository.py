from typing import List, Optional, Dict
from src.domain.models import Product, User, Document, UserAut
from src.domain.ports import ProductRepository, UserRepository, DocumentRepository, UserAutRepository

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

class InMemoryUserRepository(UserRepository):
    def __init__(self):
        # Seed initial mock users
        self._users: Dict[int, User] = {
            1: User(1, "Salem", "salem@example.com", "Administrator", True),
            2: User(2, "Jane Doe", "jane@example.com", "Developer", True),
            3: User(3, "John Smith", "john@example.com", "Guest", False)
        }
        self._next_id = 4

    def get_all(self) -> List[User]:
        return list(self._users.values())

    def get_by_id(self, user_id: int) -> Optional[User]:
        return self._users.get(user_id)

    def save(self, user: User) -> User:
        if user.id is None:
            user.id = self._next_id
            self._next_id += 1
        self._users[user.id] = user
        return user

    def delete(self, user_id: int) -> bool:
        if user_id in self._users:
            del self._users[user_id]
            return True
        return False

class InMemoryDocumentRepository(DocumentRepository):
    def __init__(self):
        # Seed initial mock documents
        self._documents: Dict[int, Document] = {
            1: Document(1, "Factura A-102", "PDF", "1.2 MB", "Pending", "Salem"),
            2: Document(2, "Contrato de Arrendamiento", "Word", "450 KB", "Approved", "Jane Doe"),
            3: Document(3, "Manual de Usuario", "PDF", "5.1 MB", "Draft", "John Smith"),
            4: Document(4, "Balance General 2025", "Excel", "12.5 MB", "Pending", "Jane Doe"),
        }
        self._next_id = 5

    def get_all(self) -> List[Document]:
        return list(self._documents.values())

    def get_by_id(self, doc_id: int) -> Optional[Document]:
        return self._documents.get(doc_id)

    def save(self, doc: Document) -> Document:
        if doc.id is None:
            doc.id = self._next_id
            self._next_id += 1
        self._documents[doc.id] = doc
        return doc

    def delete(self, doc_id: int) -> bool:
        if doc_id in self._documents:
            del self._documents[doc_id]
            return True
        return False


class InMemoryUserAutRepository(UserAutRepository):
    def __init__(self):
        # Seed initial mock useraut data
        self._users: Dict[int, UserAut] = {
            1: UserAut(1, "admin", "admin123", "TechCorp SA", "Administrator", True, "Full system access granted"),
            2: UserAut(2, "jdoe", "pass456", "DevStudio LLC", "Developer", False, ""),
            3: UserAut(3, "msmith", "secure789", "DataAnalytics Inc", "Analyst", True, "Access to special reports"),
            4: UserAut(4, "guest_user", "guest", "External Partners", "Guest", False, ""),
        }
        self._next_id = 5

    def get_all(self) -> List[UserAut]:
        return list(self._users.values())

    def get_by_id(self, user_id: int) -> Optional[UserAut]:
        return self._users.get(user_id)

    def save(self, user: UserAut) -> UserAut:
        if user.id is None:
            user.id = self._next_id
            self._next_id += 1
        self._users[user.id] = user
        return user

    def delete(self, user_id: int) -> bool:
        if user_id in self._users:
            del self._users[user_id]
            return True
        return False
