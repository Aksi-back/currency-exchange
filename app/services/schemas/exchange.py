# Схема ответа для GET /exchange?from=...&to=...&amount=...
#
# Опиши Pydantic-модель ExchangeResponse (наследуется от BaseModel):
#   - baseCurrency: CurrencyResponse
#   - targetCurrency: CurrencyResponse
#   - rate: float (или Decimal)
#   - amount: float (или Decimal)
#   - convertedAmount: float (или Decimal)
#
# CurrencyResponse можно импортировать из app.services.schemas.currency
from pydantic import BaseModel
from app.services.schemas.currency import CurrencyResponse

class ExchangeResponse(BaseModel):
    baseCurrency: CurrencyResponse
    targetCurrency: CurrencyResponse
    rate: float
    amount: float
    convertedAmount: float