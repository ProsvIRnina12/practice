from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from .db import Base

class Category(Base):
    __tablename__ = 'categories'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(100), nullable=False)
    
    books = relationship("Book", back_populates="category")

class Book(Base):
    __tablename__ = 'books'
    
    id = Column(Integer, primary_key=True)
    title = Column(String(100), nullable=False)
    description = Column(String(255))
    price = Column(Float)
    url = Column(String(255), default="")
    category_id = Column(Integer, ForeignKey('categories.id'))
    
    category = relationship("Category", back_populates="books")
