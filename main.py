"""
Точка входа в приложение.

Сюда пишем:
- создание объекта FastAPI (app = FastAPI(...));
- подключение CORS (когда дойдёшь до тестового фронтенда);
- подключение роутеров из app/controllers/;
- при желании — обработчики своих исключений → JSON {"message": "..."}.

Запуск из папки exchange:
    uvicorn main:app --reload

Документация после запуска:
    http://127.0.0.1:8000/docs

Кода логики здесь почти нет — только «сборка» приложения.
"""
from fastapi import FastAPI
from app.controllers.currencies_controller import router
from app.controllers.exchange_rates_controller import router as exchange_rates_router
from app.controllers.exchange_controller import router as exchange_controller_router
from dotenv import load_dotenv
load_dotenv()


app = FastAPI()
app.include_router(router)
app.include_router(exchange_rates_router)
app.include_router(exchange_controller_router)