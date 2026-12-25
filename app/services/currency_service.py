"""
Service: валюты.

Сюда пишем функции/методы вроде:
- list_currencies()
- get_by_code(code)
- create(name, code, sign)

Здесь:
- правила валидации «бизнес-уровня» (если нужны сверх Form);
- вызов currency_dao;
- превращение ошибок БД (например UNIQUE) в свои exceptions.

Не пишем:
- FastAPI-декораторы @app.get / @router.post;
- текст SQL.
"""

from app.dao import currency_dao
from app.services.schemas.currency import CurrencyResponse
from app.services.schemas.currency import CurrencyCreateRequest


def _to_response(row) -> CurrencyResponse:
    id, code, fullname, sign = row
    return CurrencyResponse(id=id, code=code, name=fullname, sign=sign)

def get_currencies():
    currencies = currency_dao.find_all_currencies()
    return [_to_response(row) for row in currencies]

def get_currency_by_code(code: str):
    if not code:
        return None, {"error": "Введите код валюты", "status_code": 400}
    try:
        currency = currency_dao.find_currency_by_code(code)
    except Exception as e:
        return None, {"error": str(e), "status_code": 409}
    if not currency:
        return None, {"error": "Валюта не найдена", "status_code": 404}
    return _to_response(currency[0]), None

def create_currency(currency: CurrencyCreateRequest):
    try:
        currency_dao.insert_currency(currency.code, currency.name, currency.sign)
    except Exception as e:
        return None, {"error": str(e), "status_code": 409}
    currency = currency_dao.find_currency_by_code(currency.code)
    return _to_response(currency[0]), None



