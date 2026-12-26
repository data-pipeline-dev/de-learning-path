# Автоматична перевірка — модуль 10

## Встановлення
```bash
python -m pip install -r requirements-dev.txt
```

## PostgreSQL integration test
Для завдання 7 задай `DATABASE_URL`. Тест створює ізольовану тимчасову схему, перевіряє запис і читання, а потім видаляє схему. Інші схеми не змінюються.

## Запуск
```bash
python -m pytest -v
```

Тести покривають 12 практичних сценаріїв: completeness, uniqueness, contract, blocking/warning, quarantine, unit та integration tests, reconciliation, schema drift, metrics, regression і publish gate.
