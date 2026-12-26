# Автоматична перевірка — модуль 7

У папці starter реалізуй функції з `practice.py`. Частина перевірок — unit tests, частина — інтеграційні тести PostgreSQL.

## Встановлення
```bash
python -m pip install -r requirements-dev.txt
```

## PostgreSQL
Для інтеграційних завдань задай змінну середовища `DATABASE_URL`. Тести створюють окрему тимчасову схему з випадковою назвою та видаляють її після виконання. Схеми навчальних баз не змінюються.

## Запуск
```bash
python -m pytest -v
```

Без `DATABASE_URL` unit tests працюватимуть, а чотири PostgreSQL-перевірки будуть пропущені.


## Відповідність завдань
Реалізуй task 1–12 через функції з `practice.py`: контракт, watermark, інтервали, Raw, pagination, transform, quarantine, staging, UPSERT, retries, backfill CLI та reconciliation. Інтеграційні завдання 2, 8 і 9 використовують тимчасову схему PostgreSQL.
