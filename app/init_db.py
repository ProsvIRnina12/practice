from app.db.db import engine, Base, SessionLocal
from app.db import crud

def init_database():
    # 1. Создаем таблицы в базе данных bookshelf.db
    Base.metadata.create_all(bind=engine)
    
    # 2. Открываем сессию подключения
    db = SessionLocal()
    
    try:
        # Проверяем, пуста ли база, чтобы не дублировать данные при повторном запуске
        existing_categories = crud.get_all_categories(db)
        if len(existing_categories) > 0:
            print("База данных уже содержит данные. Пропускаю инициализацию.")
            return

        print("Инициализация базы данных...")

        # 3. Добавляем две категории
        cat_programming = crud.create_category(db, title="Программирование")
        cat_fiction = crud.create_category(db, title="Фантастика")

        # 4. Добавляем книги в категорию "Программирование"
        crud.create_book(
            db, 
            title="Изучаем Python", 
            description="Классическое руководство Марка Лутца для начинающих", 
            price=1500.0, 
            category_id=cat_programming.id
        )
        crud.create_book(
            db, 
            title="Чистый код", 
            description="Создание, анализ и рефакторинг кода от Роберта Мартина", 
            price=1200.0, 
            category_id=cat_programming.id
        )

        # 5. Добавляем книги в категорию "Фантастика"
        crud.create_book(
            db, 
            title="Дюна", 
            description="Легендарный научно-фантастический роман Фрэнка Герберта", 
            price=950.0, 
            category_id=cat_fiction.id
        )
        crud.create_book(
            db, 
            title="Автостопом по галактике", 
            description="Юмористическая фантастика Дугласа Адамса", 
            price=800.0, 
            category_id=cat_fiction.id
        )

        print("✅ База данных успешно заполнена начальными данными!")

    except Exception as e:
        print(f"❌ Произошла ошибка: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    init_database()

