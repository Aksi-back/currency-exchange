# Прогресс: Обмен валют

Журнал шагов. Обновляется по ходу работы.  
Ориентир по этапам: `tz.md` (A → I).  
Правило: **не решаем проект за тебя** — только направление и фиксация факта «сделано / не сделано».

---

## Как пользоваться этим файлом

- Перед советом «что делать дальше» смотреть раздел **Текущая позиция** и **Сделано**.
- После каждого завершённого шага дописывать запись в **Лог** и обновлять чеклисты.
- Если шаг только начат — ставить `[~]`, не `[x]`.

---

## Контекст (с самого начала)

| Факт | Детали |
| --- | --- |
| Уровень | Основы SQL, немного FastAPI |
| Первый пет-проект | Обмен валют (`exchange/`) |
| Стек по договорённости | FastAPI + PostgreSQL (не SQLite, не raw http.server) |
| Учебный пример MVC | `marks/` (монолит) → `mark_mvc/` (тот же код по слоям) |
| ТЗ | `tz.md` (адаптация `task.md`) |
| Архитектура | скелет папок MVC(S) с комментариями «что писать» |

---

## Текущая позиция

**Этап по ТЗ:** E → F (курсы почти готовы, переходим к `GET /exchange`).

Прогресс (23.12):
- Все 4 роута обменных курсов (`GET /exchangeRates`, `GET /exchangeRate/{pair}`, `POST /exchangeRates`, `PATCH /exchangeRate/{pair}`) написаны, контроллер проверяет `error`, `GET /exchangeRates` проверен через HTTP (200, вложенный JSON).
- **Мелкий фикс по E:** в `update_exchange_rate` добавить проверку `if not updated_exchange_rate:` → **404** (если валюты есть, а пары нет — сейчас будет `IndexError`).
- **Следующий большой этап:** F — `GET /exchange?from=...&to=...&amount=...` (3 сценария: прямой, обратный, кросс через USD + `Decimal` + округление до 2 знаков).

---

## Сделано

### Подготовка и понимание

- [x] Прочитан / есть `task.md`
- [x] Составлено рабочее ТЗ `tz.md` (FastAPI + PostgreSQL, этапы A–I)
- [x] Разобрана идея MVC(S): controller → service → dao → БД → обратно
- [x] На учебном `marks` / `mark_mvc` увидела, как один файл режется по слоям
- [x] Поняла, зачем `APIRouter` вместо второго `FastAPI()` в controller

### Каркас проекта `exchange/`

- [x] Папки: `app/controllers`, `services`, `dao`, `schemas`, `sql/`
- [x] Файлы-заготовки с комментариями (config, database, exceptions, …)
- [x] `main.py`: `FastAPI()` + `include_router` для currencies
- [x] `uvicorn main:app --reload` успешно стартует
- [x] Открывала `/docs` / ходила на эндпоинты (404 на `/` — норма)

### Валюты (пока заглушки)

- [x] `APIRouter` в `app/controllers/currencies.py`
- [x] Черновик `GET /currencies` (заглушка; формат ещё не список по ТЗ)
- [x] Черновик `GET /currency/{code}` (заглушка)
- [x] Черновик `POST /currencies` (заглушка; вход пока не Form name/code/sign)

### Ещё не сделано (важно не потерять)

- [x] PostgreSQL: БД `currency_exchange` создана (по отчёту)
- [x] `sql/01_schema.sql` — реальный DDL (чистый SQL, ревью #3 ок)
- [x] `sql/01_schema.sql` применён к БД `currency_exchange` (по отчёту)
- [x] `sql/02_seed.sql` — 5 валют + 4 курса (USD→EUR/RUB/AUD/JPY)
- [x] `.env` + `config.py` + `database.get_connection()` + тестовый SELECT
- [x] Реальный SQL в `currency_dao.py` (`find_all`, `find_by_code`, `insert` с `commit`)
- [x] Маппинг строк БД в `CurrencyResponse` (`_to_response`, поле `name`)
- [~] Валюты по ТЗ: остались 4 правки (URL `/currency/{code}`, 404, 409 вместо 406, `Form` в POST)
- [ ] Ответы строго по формату ТЗ (`[]` список, `name`, вложенные валюты в курсах, ошибки `{"message": "..."}`)
- [ ] Курсы, `/exchange`, CORS, деплой

---

## Чеклист этапов из ТЗ

| Этап | Название | Статус |
| --- | --- | --- |
| A | Окружение: FastAPI «Hello» + PostgreSQL доступен | [x] |
| B | Только БД: schema + seed | [x] |
| C | Python ↔ PostgreSQL (соединение, простой SELECT) | [x] |
| D | Валюты: GET list, GET by code, POST | [~] D.1b готов; добить D.2–D.3 (4 правки) |
| E | Обменные курсы | [x] (остался 1 фикс: 404 в PATCH, если пары нет) |
| F | `GET /exchange` (3 сценария) | [~] следующий шаг |
| G | Слои доведены (тонкий controller) | [~] папки есть, связи service/dao нет |
| H | CORS + тестовый фронт | [ ] |
| I | Деплой | [ ] |

---

## Лог

### 2026-12-14

1. Старт пет-проекта «Обмен валют»; стек: FastAPI + PostgreSQL.
2. Написано ТЗ `tz.md` пошагово (без готового решения).
3. Создан скелет MVC(S) в `exchange/app/...` + `sql/` — в файлах комментарии, без бизнес-кода.
4. Для обучения: разобран `marks`, собран `mark_mvc` (код marks разложен по файлам без переписывания логики).

### 2026-12-14 / 15 (ночь)

5. Начат `currencies` controller: сначала ошибочно `app = FastAPI()` внутри controller — исправлено на `APIRouter`.
6. `main.py` научился импортировать и подключать router.
7. Uvicorn запущен; `GET /` → 404 (ожидаемо); рабочие пути — `/docs`, `/currencies`.
8. Зафиксировано понимание потока для `GET /currencies`: controller только приём/ответ, service → dao → SQL.

### 2026-12-15 (вечер)

9. Создан этот файл `PROGRESS.md` — журнал прогресса и «где мы сейчас».
10. Выдано задание **B.1**: БД проекта + DDL в `sql/01_schema.sql`.
11. Ревью schema: убран Python из `.sql`, DDL принят.
12. Выдано задание **B.2**: выполнить скрипт в PostgreSQL.
13. B.2 закрыт по отчёту «готово» (БД + schema).
14. Выдано задание **B.3**: `sql/02_seed.sql`.
15. B.3 принят (`INSERT 0 5`, `INSERT 0 4`).
16. Выдано задание **C.1**: config/database + тестовый SELECT.
17. C.1 принят (5 валют из БД через Python).
18. Выдано задание **D.1**: живой `GET /currencies`.
19. (18.12) Собрана цепочка `dao → service → controller` для всех 3 роутов валют, добавлен `commit()` в `sql_execute`.
20. Выдано задание **D.1b**: маппинг строк БД в формат ТЗ (`{id, name, code, sign}`).
21. (21.12) D.1b принят (`_to_response`, `CurrencyResponse`, `status_code=201` на POST). Выдано задание добить D.2–D.3 (4 правки) перед этапом E.
22. (22.12) Вынесен `sql_execute` в `database.py`, написан `exchange_rate_dao.py`, `find_all_exchange_rates()` проверен через `test.py` (4 курса с `Decimal`). Выдано задание: поправить имя таблицы в INSERT/UPDATE и начать `exchange_rate_service.py`.
23. (23.12) Дописаны все 4 эндпоинта курсов (controller + service), `GET /exchangeRates` проверен по HTTP (200). Остался фикс 404 в `update_exchange_rate` для несуществующей пары, дальше этап F (`/exchange`).

---

## Следующие шаги (очередь, не прыгать через два)

1. **Сейчас:** D.2–D.3 — закрыть 4 правки по валютам (`/currency/{code}`, 404, 409 вместо 406, `Form` в POST).
2. Этап E — обменные курсы (`GET /exchangeRates`, `GET /exchangeRate/{pair}`, `POST`, `PATCH`).
3. Этап F — `GET /exchange` (3 сценария).

---

## Заметки / решения

- Тело `POST`/`PATCH` — form-urlencoded (`Form`), не JSON — так ждёт тестовый фронт.
- В JSON поле `name`, в БД колонка `FullName`.
- Удаление (DELETE) сущностей в этой версии не делаем.
