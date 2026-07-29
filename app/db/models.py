from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .db import Base

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, unique=True, index=True, nullable=False)

    # Каскадное удаление связанных книг на уровне ORM
    books = relationship(
        "Book", 
        back_populates="category_rel", 
        cascade="all, delete-orphan"
    )

class Book(Base):
    __tablename__ = "books"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True, nullable=False)
    description = Column(String, nullable=True)
    price = Column(Float, nullable=False)
    url = Column(String, nullable=True)
    
    # Каскадное удаление на уровне базы данных (ondelete="CASCADE")
    category_id = Column(
        Integer, 
        ForeignKey("categories.id", ondelete="CASCADE"), 
        nullable=False
    )

    # Связь с моделью Category
    category_rel = relationship("Category", back_populates="books")
