from pydantic import BaseModel, ConfigDict, Field
from typing import List, Optional

# --- Схемы для Книг ---

class BookBase(BaseModel):
    title: str = Field(..., min_length=1, description="Название книги не должно быть пустым")
    description: Optional[str] = None
    price: float = Field(..., gt=0, description="Цена должна быть больше 0")
    url: Optional[str] = None
    category_id: int

class BookCreate(BookBase):
    pass

class BookUpdate(BaseModel):
    title: Optional[str] = Field(None, min_length=1, description="Название книги не должно быть пустым")
    description: Optional[str] = None
    price: Optional[float] = Field(None, gt=0, description="Цена должна быть больше 0")
    url: Optional[str] = None
    category_id: Optional[int] = None

class BookResponse(BookBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# --- Схемы для Категорий ---

class CategoryBase(BaseModel):
    title: str = Field(..., min_length=1, description="Название категории не должно быть пустым")

class CategoryCreate(CategoryBase):
    pass

class CategoryUpdate(CategoryBase):
    title: str = Field(..., min_length=1, description="Название категории не должно быть пустым")

class CategoryResponse(CategoryBase):
    id: int
    books: List[BookResponse] = []
    model_config = ConfigDict(from_attributes=True)
