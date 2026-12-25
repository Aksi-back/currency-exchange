-- Схема базы данных (этап B из tz.md).
--
-- Сюда пишем DDL:
-- 1) CREATE TABLE Currencies (...);
-- 2) CREATE TABLE ExchangeRates (...);
--
-- Обязательно предусмотреть:
-- - PRIMARY KEY + автоинкремент для ID;
-- - UNIQUE на Currencies.Code;
-- - FOREIGN KEY BaseCurrencyId / TargetCurrencyId → Currencies.ID;
-- - UNIQUE на пару (BaseCurrencyId, TargetCurrencyId);
-- - Rate как NUMERIC с 6 знаками после запятой (не float).
--
-- Как пользоваться (когда напишешь SQL):
--   psql -U <user> -d currency_exchange -f sql/01_schema.sql

CREATE TABLE Currencies (
    Id SERIAL PRIMARY KEY,
    Code varchar NOT NULL UNIQUE,
    FullName varchar NOT NULL,
    Sign varchar NOT NULL 
);

CREATE TABLE ExchangeRates (
    Id SERIAL PRIMARY KEY,
    BaseCurrencyId INTEGER NOT NULL,
    TargetCurrencyId INTEGER NOT NULL,
    Rate NUMERIC(18, 6) NOT NULL,
    FOREIGN KEY (BaseCurrencyId) REFERENCES Currencies(Id),
    FOREIGN KEY (TargetCurrencyId) REFERENCES Currencies(Id),
    UNIQUE (BaseCurrencyId, TargetCurrencyId)
);