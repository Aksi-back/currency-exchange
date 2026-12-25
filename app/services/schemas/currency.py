"""
Схемы валюты.

Сюда пишем Pydantic-модели ответа, например:
- CurrencyResponse с полями id, name, code, sign

Важно: в БД колонка FullName, в JSON поле называется name.
Маппинг FullName → name делаем при сборке ответа
(в service или здесь через alias / from_attributes — реши сама).

Отдельные схемы для входной формы POST можно не делать,
если используешь Form(...) прямо в controller —
но модель ответа лучше описать явно.
"""
from pydantic import BaseModel

class CurrencyResponse(BaseModel):
    id: int
    code: str
    name: str
    sign: str


class CurrencyCreateRequest(BaseModel):
    code: str
    name: str
    sign: str