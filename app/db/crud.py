from sqlalchemy.orm import Session
from .models import Book, Category

# --- CRUD для Категорий ---

def create_category(db: Session, title: str):
    db_item = Category(title=title)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def get_all_categories(db: Session):
    return db.query(Category).all()

def get_category_by_id(db: Session, category_id: int):
    return db.query(Category).filter(Category.id == category_id).first()

def update_category(db: Session, category_id: int, title: str):
    db_category = get_category_by_id(db, category_id)
    if db_category:
        db_category.title = title
        db.commit()
        db.refresh(db_category)
    return db_category

def delete_category(db: Session, category_id: int):
    db_category = get_category_by_id(db, category_id)
    if db_category:
        db.delete(db_category)
        db.commit()
        return True
    return False


# --- CRUD для Книг ---

def create_book(db: Session, title: str, description: str, price: float, category_id: int):
    db_item = Book(title=title, description=description, price=price, category_id=category_id)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

def get_all_books(db: Session, category_id: int = None):
    query = db.query(Book)
    if category_id:
        query = query.filter(Book.category_id == category_id)
    return query.all()

def get_book_by_id(db: Session, book_id: int):
    return db.query(Book).filter(Book.id == book_id).first()

def update_book(db: Session, book_id: int, title: str, description: str, price: float, category_id: int):
    db_book = get_book_by_id(db, book_id)
    if db_book:
        db_book.title = title
        db_book.description = description
        db_book.price = price
        db_book.category_id = category_id
        db.commit()
        db.refresh(db_book)
    return db_book

def delete_book(db: Session, book_id: int):
    db_book = get_book_by_id(db, book_id)
    if db_book:
        db.delete(db_book)
        db.commit()
        return True
    return False
