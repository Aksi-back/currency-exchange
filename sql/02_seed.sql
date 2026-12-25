-- Стартовые данные (seed).
--
-- Сюда пишем INSERT:
-- - несколько валют (USD, EUR, RUB, AUD, JPY — минимум);
-- - несколько курсов, в том числе с участием USD
--   (понадобятся для кросс-курса в /exchange).
--
-- Запускать после 01_schema.sql:
--   psql -U <user> -d currency_exchange -f sql/02_seed.sql

INSERT INTO Currencies (Code, FullName, Sign) 
VALUES ('USD', 'United States Dollar', '$'),
       ('EUR', 'Euro', '€'),
       ('RUB', 'Russian Ruble', '₽'),
       ('AUD', 'Australian Dollar', '$'),
       ('JPY', 'Japanese Yen', '¥');

INSERT INTO ExchangeRates (BaseCurrencyId, TargetCurrencyId, Rate) 
VALUES (1, 2, 0.85),
       (1, 3, 75.00),
       (1, 4, 1.30),
       (1, 5, 140.00);