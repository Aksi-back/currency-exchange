"""
Service: обменные курсы.

Сюда пишем функции, например:
- get_exchange_rates()
- get_exchange_rate_by_pair(pair: str)
- create_exchange_rate(...)
- update_exchange_rate(pair: str, rate: ...)

Здесь:
- разбор пары кодов из строки вида "USDRUB" -> ("USD", "RUB") и проверка длины/корректности;
- маппинг строк из БД в ExchangeRateResponse (с вложенными baseCurrency и targetCurrency);
- вызов exchange_rate_dao (и при необходимости currency_dao, чтобы найти id валют по кодам);
- обработка ситуаций: пара не найдена (404), валюта не существует (404), пара уже есть (409).

Не пишем:
- FastAPI-декораторы @router.get / @router.post;
- текст SQL.
"""


from app.services.schemas.exchange_rate import ExchangeRateResponse
from app.services.schemas.currency import CurrencyResponse
from app.dao import exchange_rate_dao
from app.services.currency_service import get_currency_by_code
from app.services.schemas.exchange_rate import ExchangeRateCreateRequest


def _to_response(row) -> ExchangeRateResponse:
    id, rate, basecurrencyid, basecurrencycode, \
    basecurrencyfullname, basecurrencysign, targetcurrencyid, targetcurrencycode, targetcurrencyfullname, \
    targetcurrencysign = row
    return ExchangeRateResponse(id=id, rate=rate, baseCurrency=CurrencyResponse(id=basecurrencyid, code=basecurrencycode, 
    name=basecurrencyfullname, sign=basecurrencysign), targetCurrency=CurrencyResponse(id=targetcurrencyid, 
    code=targetcurrencycode, name=targetcurrencyfullname, sign=targetcurrencysign))

def get_exchange_rates():
    exchange_rates = exchange_rate_dao.find_all_exchange_rates()
    return [_to_response(row) for row in exchange_rates]

def get_exchange_rate(pair: str):

    if len(pair) != 6:
        return None, {"error": "Пара должна содержать 6 символов", "status_code": 400}
    base_currency, target_currency = pair[:3], pair[3:]

    exchange_rate = exchange_rate_dao.find_exchange_rate_by_codes(base_currency, target_currency)

    if not exchange_rate:
        return None, {"error": "Обменный курс не найден", "status_code": 404}
    return _to_response(exchange_rate[0]), None

def create_exchange_rate(rate: ExchangeRateCreateRequest):

    base_currency, base_err = get_currency_by_code(rate.baseCurrencyCode)
    target_currency, target_err = get_currency_by_code(rate.targetCurrencyCode)

    if base_err or target_err:
        return None, {"error": "Одна или обе валюты не найдены", "status_code": 404}

    try:
        exchange_rate_dao.insert_exchange_rate(base_currency.id, target_currency.id, rate.rate)
    except Exception:
        return None, {"error": "Ошибка при создании обменного курса", "status_code": 409}
        
    exchange_rate = exchange_rate_dao.find_exchange_rate_by_codes(rate.baseCurrencyCode, rate.targetCurrencyCode)
    return _to_response(exchange_rate[0]), None

def update_exchange_rate(pair: str, rate: float):
    
    if len(pair) != 6:
        return None, {"error": "Пара должна содержать 6 символов", "status_code": 400}

    base_code, target_code = pair[:3], pair[3:]
    base_currency, base_err = get_currency_by_code(base_code)
    target_currency, target_err = get_currency_by_code(target_code)

    if base_err or target_err:
        return None, {"error": "Одна или обе валюты не найдены", "status_code": 404}

    try:
        exchange_rate_dao.update_exchange_rate(base_currency.id, target_currency.id, rate)
    except Exception:
        return None, {"error": "Ошибка при обновлении обменного курса", "status_code": 409}
    updated_exchange_rate = exchange_rate_dao.find_exchange_rate_by_codes(base_code, target_code)
    if not updated_exchange_rate:
        return None, {"error": "Обменный курс не найден", "status_code": 404}
    return _to_response(updated_exchange_rate[0]), None