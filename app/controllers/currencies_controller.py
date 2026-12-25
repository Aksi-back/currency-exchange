"""
Controller: валюты.

Сюда пишем роуты:
- GET  /currencies
- GET  /currency/{code}
- POST /currencies

В каждом хендлере:
1) достать вход (path / Form-поля);
2) вызвать currency_service;
3) вернуть Response со статусом 200/201/... или ошибку.

Не пишем:
- SQL;
- проверку UNIQUE руками через сложный SQL — это dao/БД;
- расчёт обмена.
"""
from fastapi import APIRouter, HTTPException
from app.services import currency_service
from app.services.schemas.currency import CurrencyCreateRequest
router = APIRouter()

@router.get("/currencies")
def get_currencies():
    return currency_service.get_currencies()

@router.get("/currencies/{code}")
def get_currency(code: str):
    result, error = currency_service.get_currency_by_code(code)
    if error:
        print('error:', error)
        raise HTTPException(status_code=error["status_code"], detail=error["error"])
    return result

@router.post("/currencies", status_code=201)
def create_currency(currency: CurrencyCreateRequest):
    result, error = currency_service.create_currency(currency)
    if error :
        raise HTTPException(status_code=error["status_code"], detail=error["error"])
    return result
