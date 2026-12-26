# Автоматична перевірка — модуль 6 (PostgreSQL та моделювання)

## Підготовка
Встанови залежності:
```bash
python -m pip install -r requirements-dev.txt
```

Задай `DATABASE_URL` для окремої навчальної PostgreSQL. Тести створюють випадкову тимчасову схему та видаляють лише її. Не використовуй production-базу.

Збережи SQL кожного завдання в `answers/task_01.sql` ... `answers/task_12.sql`. Запити мають створювати таблиці без жорстко заданої назви схеми — pytest встановлює власний search_path.

## Запуск
```bash
python -m pytest -v
```
