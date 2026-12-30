# Бизнес-логика расчёта обмена валют (GET /exchange)
#
# Полезные импорты:
#   from decimal import Decimal, ROUND_HALF_UP
#   from app.dao import exchange_rate_dao
#   from app.services.schemas.currency import CurrencyResponse
#   from app.services.schemas.exchange import ExchangeResponse
#
# Функция exchange(from_code: str, to_code: str, amount: Decimal):
#   1. (Сценарий 1) Ищем прямой курс: exchange_rate_dao.find_exchange_rate_by_codes(from_code, to_code)
#   2. Если не нашли — пока возвращаем None, {"error": "Обменный курс не найден", "status_code": 404}
#   3. Если нашли — берём row = rows[0], считаем convertedAmount через Decimal и ROUND_HALF_UP до 2 знаков
#   4. Возвращаем ExchangeResponse(...), None
from decimal import Decimal
from app.services.currency_service import get_currency_by_code
from app.services.schemas.exchange import ExchangeResponse
from app.dao import exchange_rate_dao
from decimal import ROUND_HALF_UP

def exchange(from_code: str, to_code: str, amount: Decimal):

    from_currency, from_err = get_currency_by_code(from_code)
    to_currency, to_err = get_currency_by_code(to_code)

    if from_err or to_err:
        return None, {"error": "Одна или обе валюты не найдены", "status_code": 404}

    exchange_rate = exchange_rate_dao.find_exchange_rate_by_codes(from_currency.code, to_currency.code)

    if not exchange_rate:
        exchange_rate = exchange_rate_dao.find_exchange_rate_by_codes(to_currency.code, from_currency.code)
        if not exchange_rate:
            return None, {"error": "Обменный курс не найден", "status_code": 404}
        rate = Decimal(1.0) / exchange_rate[0][1]
    else:
        rate = exchange_rate[0][1]
    converted = (amount * rate).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
    return ExchangeResponse(
        baseCurrency=from_currency, 
        targetCurrency=to_currency, 
        rate=rate, 
        amount=amount, 
        convertedAmount=converted
    ), None