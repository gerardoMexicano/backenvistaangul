from abc import ABC, abstractmethod
from typing import List, Optional
from src.domain.models import Product, User, Document, UserAut

class ProductRepository(ABC):
    @abstractmethod
    def get_all(self) -> List[Product]:
        pass

    @abstractmethod
    def get_by_id(self, product_id: int) -> Optional[Product]:
        pass

    @abstractmethod
    def save(self, product: Product) -> Product:
        pass

    @abstractmethod
    def delete(self, product_id: int) -> bool:
        pass

class UserRepository(ABC):
    @abstractmethod
    def get_all(self) -> List[User]:
        pass

    @abstractmethod
    def get_by_id(self, user_id: int) -> Optional[User]:
        pass

    @abstractmethod
    def save(self, user: User) -> User:
        pass

    @abstractmethod
    def delete(self, user_id: int) -> bool:
        pass

class DocumentRepository(ABC):
    @abstractmethod
    def get_all(self) -> List[Document]:
        pass

    @abstractmethod
    def get_by_id(self, doc_id: int) -> Optional[Document]:
        pass

    @abstractmethod
    def save(self, doc: Document) -> Document:
        pass

    @abstractmethod
    def delete(self, doc_id: int) -> bool:
        pass


class UserAutRepository(ABC):
    @abstractmethod
    def get_all(self) -> List[UserAut]:
        pass

    @abstractmethod
    def get_by_id(self, user_id: int) -> Optional[UserAut]:
        pass

    @abstractmethod
    def save(self, user: UserAut) -> UserAut:
        pass

    @abstractmethod
    def delete(self, user_id: int) -> bool:
        pass
