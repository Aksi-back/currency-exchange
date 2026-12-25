"""
DAO: таблица Currencies.

Сюда пишем SQL-функции, например:
- find_all()
- find_by_code(code)
- insert(code, full_name, sign)

Используем параметризованные запросы (никакой f-строки с данными).
Соединение берём из database.py.

Не решаем, какой HTTP-код вернуть клиенту —
при проблемах поднимаем исключение или возвращаем None
(как договоришься с service).
"""

from app.database import sql_execute

def find_all_currencies():
    return sql_execute('SELECT * FROM currencies;')


def find_currency_by_code(code):
    return sql_execute(
        'SELECT * FROM currencies WHERE code = %s;', 
        (code,)
    )

def insert_currency(code, fullname, sign):
    return sql_execute(
        'INSERT INTO currencies (code, fullname, sign) VALUES (%s, %s, %s);',
        (code, fullname, sign)
    )
    