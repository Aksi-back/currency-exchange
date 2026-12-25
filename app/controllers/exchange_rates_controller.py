"""
Controller: обменные курсы.

Сюда пишем роуты:
- GET   /exchangeRates
- GET   /exchangeRate/{pair}
- POST  /exchangeRates
- PATCH /exchangeRate/{pair}

В каждом хендлере:
1) достать вход (path-параметр pair вроде USDRUB / Form-поля);
2) вызвать exchange_rate_service;
3) вернуть ответ со статусом 200/201 или ошибку (400, 404, 409, 500).

Потом не забудь подключить этот router в main.py через app.include_router(...).

Не пишем:
- SQL;
- формулы расчёта обмена.
"""

from fastapi import APIRouter, HTTPException
from app.services import exchange_rate_service
from app.services.schemas.exchange_rate import ExchangeRateCreateRequest
router = APIRouter()

@router.get("/exchangeRates")
def get_exchange_rates():
    return exchange_rate_service.get_exchange_rates()

@router.get("/exchangeRate/{pair}")
def get_exchange_rate(pair: str):
    result, error = exchange_rate_service.get_exchange_rate(pair)
    if error:
        raise HTTPException(status_code=error["status_code"], detail=error["error"])
    return result

@router.post("/exchangeRates", status_code=201)
def create_exchange_rate(exchange_rate: ExchangeRateCreateRequest):
    result, error = exchange_rate_service.create_exchange_rate(exchange_rate)
    if error:
        raise HTTPException(status_code=error["status_code"], detail=error["error"])
    return result

@router.patch("/exchangeRate/{pair}", status_code=200)
def update_exchange_rate(pair: str, rate: float):
    result, error = exchange_rate_service.update_exchange_rate(pair, rate)
    if error:
        raise HTTPException(status_code=error["status_code"], detail=error["error"])
    return result