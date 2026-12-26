# Автоматична перевірка домашніх завдань модуля 7

Збережи артефакти кожного уроку у відповідній папці `homework/lesson_7_X/`:

| Урок | Обов'язкові результати |
|---|---|
| 7.1 | `pipeline_design.md` |
| 7.2 | `etl_elt_architecture.md` |
| 7.3 | `extract_report.csv`, `answer.md` |
| 7.4 | `clean_orders.csv`, `rejected_orders.csv`, `sales_summary.csv` |
| 7.5 | `upsert.sql` |
| 7.6 | `run_report.json` |
| 7.7 | Повний проєкт `orders_etl/` і `reports/reconciliation.json` |

Запуск з кореня `Module_7_ETL_Pipelines`:

```bash
python -m pip install -r homework_tests/requirements-dev.txt
python -m pytest homework_tests -v
```

Перевірки звіряють структуру рішень і контрольні результати з умов. Для уроків 7.4 та 7.7 тестуються також фактичні CSV/JSON-результати. SQL-процедури та підключення до PostgreSQL додатково перевіряй у навчальній БД.
