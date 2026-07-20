from pydantic import BaseModel
from typing import Optional

# --- Схемы для Категорий ---
class CategoryBase(BaseModel):
    title: str

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(CategoryBase):
    pass

class Category(CategoryBase):
    id: int

    class Config:
        from_attributes = True  # Это аналог orm_mode для Pydantic v2


# --- Схемы для Книг ---
class BookBase(BaseModel):
    title: str
    description: Optional[str] = None
    price: float
    category_id: int

class BookCreate(BookBase):
    pass

class BookUpdate(BookBase):
    pass

class Book(BookBase):
    id: int

    class Config:
        from_attributes = True
