from sqlalchemy.orm import Session
from .models import Book, Category

# --- Операции для Категорий ---

# Создание категории (оставляем как было)
def create_category(db: Session, title: str):
    db_item = Category(title=title)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# Переименовали, чтобы функция соответствовала вызову в init_db.py и main.py
def get_all_categories(db: Session):
    return db.query(Category).all()

# Оставляем старое имя как альтернативу (для совместимости, если нужно)
def get_categories(db: Session):
    return get_all_categories(db)


# --- Операции для Книг ---

# Изменили имена аргументов (desc -> description, cat_id -> category_id)
# Теперь вызов в init_db.py с именованными аргументами сработает без ошибок!
def create_book(db: Session, title: str, description: str, price: float, category_id: int):
    db_item = Book(title=title, description=description, price=price, category_id=category_id)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

# Переименовали, чтобы функция соответствовала вызову в main.py
def get_all_books(db: Session):
    return db.query(Book).all()

# Оставляем старое имя как альтернативу
def get_books(db: Session):
    return get_all_books(db)


# --- Другие операции ---

def update_book_price(db: Session, book_id: int, new_price: float):
    book = db.query(Book).filter(Book.id == book_id).first()
    if book:
        book.price = new_price
        db.commit()
    return book

def delete_book(db: Session, book_id: int):
    book = db.query(Book).filter(Book.id == book_id).first()
    if book:
        db.delete(book)
        db.commit()
    return True
