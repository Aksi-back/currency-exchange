"""
Подключение к PostgreSQL.

Сюда пишем:
- создание соединения / пула соединений;
- функцию вида get_connection() или get_db(),
  которую будут вызывать dao-файлы;
- закрытие соединения после запроса (если нужно).

Не пишем:
- конкретные SELECT/INSERT по валютам;
- HTTP-коды и JSON-ответы.

Настройки берём из config.py.
"""
import psycopg2
from app import config

def get_connection():
    return psycopg2.connect(
        host=config.DB_HOST,
        port=config.DB_PORT,
        database=config.DB_NAME,
        user=config.DB_USER,
        password=config.DB_PASSWORD,
    )

def sql_execute(query, params=None):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(query, params)
    rows = None
    if query.strip().startswith("SELECT"):
        rows = cur.fetchall()
    else:
        conn.commit()
    cur.close()
    conn.close()
    return rows