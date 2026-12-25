"""
Схемы обменного курса.

Сюда пишем Pydantic-модели вроде:
- ExchangeRateResponse:
    id, baseCurrency, targetCurrency, rate

baseCurrency и targetCurrency — вложенные CurrencyResponse,
не просто числа id.

Эти схемы должны совпадать с примерами из tz.md.
"""
from pydantic import BaseModel
from app.services.schemas.currency import CurrencyResponse

class ExchangeRateResponse(BaseModel):
    id: int
    baseCurrency: CurrencyResponse
    targetCurrency: CurrencyResponse
    rate: float


class ExchangeRateCreateRequest(BaseModel):
    baseCurrencyCode: str
    targetCurrencyCode: str
    rate: float