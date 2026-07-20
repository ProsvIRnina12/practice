from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.db.db import SessionLocal
from app.db import crud
from app import schemas

router = APIRouter(
    prefix="/books",
    tags=["books"]
)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=List[schemas.Book])
def read_books(category_id: Optional[int] = Query(None, description="Фильтр по ID категории"), db: Session = Depends(get_db)):
    return crud.get_all_books(db, category_id=category_id)

@router.get("/{book_id}", response_model=schemas.Book)
def read_book(book_id: int, db: Session = Depends(get_db)):
    db_book = crud.get_book_by_id(db, book_id)
    if not db_book:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return db_book

@router.post("/", response_model=schemas.Book, status_code=status.HTTP_201_CREATED)
def create_book(book: schemas.BookCreate, db: Session = Depends(get_db)):
    # Валидация бизнес-логики: существует ли категория
    category = crud.get_category_by_id(db, book.category_id)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f"Категория с ID {book.category_id} не существует"
        )
    return crud.create_book(
        db, 
        title=book.title, 
        description=book.description, 
        price=book.price, 
        category_id=book.category_id
    )

@router.put("/{book_id}", response_model=schemas.Book)
def update_book(book_id: int, book: schemas.BookUpdate, db: Session = Depends(get_db)):
    # Валидация категории перед изменением книги
    category = crud.get_category_by_id(db, book.category_id)
    if not category:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, 
            detail=f"Категория с ID {book.category_id} не существует"
        )
    
    db_book = crud.update_book(
        db, 
        book_id=book_id,
        title=book.title,
        description=book.description,
        price=book.price,
        category_id=book.category_id
    )
    if not db_book:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return db_book

@router.delete("/{book_id}")
def delete_book(book_id: int, db: Session = Depends(get_db)):
    success = crud.delete_book(db, book_id)
    if not success:
        raise HTTPException(status_code=404, detail="Книга не найдена")
    return {"message": "Книга успешно удалена"}
