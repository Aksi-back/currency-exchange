# Контроллер для GET /exchange
#
# Полезные импорты:
#   from decimal import Decimal
#   from fastapi import APIRouter, HTTPException, Query
#   from app.services import exchange_service
#
# Создай router = APIRouter()
#
# Роут:
#   GET /exchange
#   Параметры:
#     from_code: str = Query(alias="from")
#     to_code: str = Query(alias="to")
#     amount: Decimal = Query(...)
#
#   Вызываешь exchange_service.exchange(from_code, to_code, amount),
#   проверяешь error (если есть -> raise HTTPException), возвращаешь result.
#
# Не забудь подключить этот router в main.py!

from fastapi import APIRouter, HTTPException
from app.services import exchange_service
from app.services.schemas.exchange import ExchangeResponse
from decimal import Decimal
from fastapi import Query
router = APIRouter()

@router.get("/exchange")
def exchange(from_code: str = Query(alias="from"), to_code: str = Query(alias="to"), amount: Decimal = Query(...)):
    result, error = exchange_service.exchange(from_code, to_code, amount)
    if error:
        raise HTTPException(status_code=error["status_code"], detail=error["error"])
    return result