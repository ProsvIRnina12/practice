from app.db.db import SessionLocal
from app.db import crud

def display_data():
    # Открываем сессию базы данных
    db = SessionLocal()
    
    try:
        print("\n=============================================")
        print("          СПИСОК КАТЕГОРИЙ ТОВАРОВ           ")
        print("=============================================")
        categories = crud.get_all_categories(db)
        for cat in categories:
            print(f"ID: {cat.id} | Название: {cat.title}")
            
        print("\n=============================================")
        print("                СПИСОК КНИГ                  ")
        print("=============================================")
        books = crud.get_all_books(db)
        for book in books:
            cat_name = book.category.title if book.category else "Без категории"
            print(f"📖 ID: {book.id}")
            print(f"   Название:  {book.title}")
            print(f"   Описание:  {book.description}")
            print(f"   Цена:      {book.price} руб.")
            print(f"   Категория: {cat_name}")
            print("-" * 45)
            
    except Exception as e:
        print(f"❌ Ошибка чтения данных: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    display_data()
