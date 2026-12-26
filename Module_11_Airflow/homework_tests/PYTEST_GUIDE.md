# Автоматичні перевірки домашніх завдань модуля 11

Збережи матеріали у `homework/lesson_11_X/`:

- 11.1 `workflow.md`
- 11.2 `airflow_architecture.md`
- 11.3 `dags/basic_pipeline.py`
- 11.4 `schedule.md`
- 11.5 `dags/features_pipeline.py`, `run_evidence.json`
- 11.6 `dags/retry_pipeline.py`, `retry_evidence.json`
- 11.7 `dags/orders_postgres_integration.py`, `reconciliation.json`
- 11.8 `dags/orders_docker_pipeline.py`, `run_evidence.json`

Запуск з папки `Module_11_Airflow`:

```bash
python -m pip install -r homework_tests/requirements-dev.txt
python -m pytest homework_tests -v
```

Цей набір виконує синтаксичну та структурну перевірку DAG-файлів і перевіряє збережені результати запусків. Для повної перевірки DAG потрібне локальне середовище Airflow 2.10.5, Docker та PostgreSQL; окремо перевіряй DAG у UI.
