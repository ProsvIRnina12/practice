from fastapi import FastAPI
from app.api import categories, books
from app.db.db import engine, Base

# Инициализируем таблицы в БД (если их ещё нет)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Bookshelf API",
    description="API для управления каталогом книг и категорий",
    version="1.0.0"
)

# Простой эндпоинт проверки работоспособности (Health check)
@app.get("/health", tags=["system"])
def health_check():
    return {"status": "ok", "message": "Сервис работает в штатном режиме"}

# Подключаем роутеры
app.include_router(categories.router)
app.include_router(books.router)
