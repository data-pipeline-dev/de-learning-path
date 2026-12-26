# Автоматична перевірка — фінальний проєкт

## Підготовка
Відкрий папку `starter` як локальний проєкт у PyCharm. Реалізуй API функцій у `src/pipeline.py` та скопіюй цей тестовий набір у `tests/test_pipeline.py`, або запускай тести з наданої папки.

## Запуск
```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

Тести автоматично перевіряють:
- незмінність Raw та аудит Extract;
- 8 received / 6 accepted / 2 rejected / 3 990.00;
- збагачення accepted даних;
- наявність UPSERT та audit логіки в Load;
- reconciliation та контроль target;
- читабельність Spark Parquet;
- JSON звіт.

Тести 4–5 перевіряють ключові гарантії Load і Quality Check на рівні коду. Для повної інтеграційної перевірки цих етапів запусти DAG у локальному Airflow та звір PostgreSQL за командами з README.
