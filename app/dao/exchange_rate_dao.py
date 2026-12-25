"""
DAO: таблица ExchangeRates.

Сюда пишем SQL-функции, например:
- find_all_exchange_rates()              # с JOIN к Currencies (дважды: для base и target)
- find_exchange_rate_by_codes(base_code, target_code)
- insert_exchange_rate(base_id, target_id, rate)
- update_exchange_rate(base_id, target_id, rate)

Используем параметризованные запросы (%s) и get_connection() из app.database.

Не пишем:
- HTTP-коды;
- разбор строки "USDRUB";
- формулы 1/rate и кросс-курс.
"""

from app.database import sql_execute


def find_all_exchange_rates():
    return sql_execute(
        'SELECT er.id, er.rate, bc.id, bc.code, bc.fullname, bc.sign, tc.id, tc.code, tc.fullname, tc.sign FROM exchangerates er JOIN currencies bc ON er.basecurrencyid = bc.id JOIN currencies tc ON er.targetcurrencyid = tc.id;'
        )


def find_exchange_rate_by_codes(base_code, target_code):
    return sql_execute(
        'SELECT er.id, er.rate, bc.id, bc.code, bc.fullname, bc.sign, tc.id, tc.code, tc.fullname, tc.sign FROM exchangerates er JOIN currencies bc ON er.basecurrencyid = bc.id JOIN currencies tc ON er.targetcurrencyid = tc.id WHERE bc.code = %s AND tc.code = %s;',
        (base_code, target_code)
        )

def insert_exchange_rate(basecurrencyid, targetcurrencyid, rate):
    return sql_execute(
        'INSERT INTO exchangerates (basecurrencyid, targetcurrencyid, rate) VALUES (%s, %s, %s);', 
        (basecurrencyid, targetcurrencyid, rate)
        )

def update_exchange_rate(basecurrencyid, targetcurrencyid, rate):
    return sql_execute(
        'UPDATE exchangerates SET rate = %s WHERE basecurrencyid = %s AND targetcurrencyid = %s;', 
        (rate, basecurrencyid, targetcurrencyid)
        )