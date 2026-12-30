# import requests


# headers = {
#     "Content-Type": "application/json",
#     "Accept": "application/json",
#     "Authorization": "Bearer 1234567890"
# }
# response = requests.get("http://127.0.0.1:8000/users/?name=John&age=20", headers=headers)
# print(response.json())
# print(response.status_code)
# print(response.headers)

from app.database import get_connection
from app.dao.currency_dao import find_all_currencies, find_currency_by_code
from app.dao.exchange_rate_dao import find_all_exchange_rates
from app.services.exchange_rate_service import get_exchange_rate
from app.services.schemas.exchange_rate import ExchangeRateCreateRequest
from app.services.exchange_rate_service import update_exchange_rate
import requests

response = requests.get("http://127.0.0.1:8000/exchange?from=RUB&to=JPY&amount=100")
print('response:', response.json())
print('status_code:', response.status_code)
print('headers:', response.headers)

# print(create_exchange_rate(ExchangeRateCreateRequest(baseCurrencyCode="EUR", targetCurrencyCode="JPY", rate=70.0)))

