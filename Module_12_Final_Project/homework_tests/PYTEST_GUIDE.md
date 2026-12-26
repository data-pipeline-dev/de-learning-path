# Автоматичні acceptance checks фінального проєкту

Розмісти готовий проєкт у `homework/orders_pipeline/`. Обов'язкові артефакти кожного етапу:

- 12.1 `docs/data_contract.md`, `docs/architecture.md`, `docs/acceptance_criteria.md`, схема архітектури
- 12.2 `reports/extract_report.json` та незмінні Raw-копії з SHA-256
- 12.3 accepted/rejected CSV, `reports/transform_report.json`, Spark Parquet mart
- 12.4 `tests/test_quality.py`, `reports/quality_report.json`
- 12.5 `dags/orders_final_pipeline.py`, `reports/airflow_run.json`
- 12.6 `Dockerfile`, `compose.yaml`, `.env.example`, `.gitignore`
- 12.7 `README.md` з інструкцією відтворення

Запуск з папки `Module_12_Final_Project`:

```bash
python -m pip install -r homework_tests/requirements-dev.txt
python -m pytest homework_tests -v
```

Це acceptance checks артефактів і контрольних результатів. Повний запуск потребує локальних Python, PostgreSQL, Java/Spark, Airflow та Docker. Тести не підміняють інтеграційний запуск усієї системи.

## Контракт звітів

12.2 `extract_report.json` містить run_id та вкладені об'єкти orders і customers; кожен має source_file, row_count, checksum. Raw-копії розміщуй у `data/raw/<run_id>/`.

12.3 `transform_report.json`: received, accepted, rejected, accepted_amount. Accepted CSV — `data/processed/accepted.csv`; rejected CSV — `data/rejected/rejected.csv`.

12.4 `quality_report.json`: passed, publish_allowed, critical_contract_failure_blocks_load.

12.5 `airflow_run.json`: successful_tasks, accepted, rejected, accepted_amount.

Для 12.6 використовуй два окремі PostgreSQL-сервіси та named volumes; імена сервісів airflow-db і business-db мають збігатися з тестовою конфігурацією.
