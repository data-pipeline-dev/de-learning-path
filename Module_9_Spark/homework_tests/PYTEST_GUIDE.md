# Автоматичні перевірки домашніх завдань модуля 9

Збережи артефакти в `homework/lesson_9_X/`:

- 9.1 `big_data_assessment.md`
- 9.2 `spark_result.json`
- 9.3 `spark_architecture.md`
- 9.4 `customer_summary.csv`, `run_report.json`
- 9.5 `spark_sql_summary.csv`, `comparison.md`
- 9.6 `parquet_validation.json` і каталог `parquet_output/`
- 9.7 `operation_classification.md`
- 9.8 `cache_results.json`, `explain_comparison.txt`

Запуск з папки `Module_9_Spark`:

```bash
python -m pip install -r homework_tests/requirements-dev.txt
python -m pytest homework_tests -v
```

Для виконання самих Spark-завдань потрібне середовище Java + PySpark з уроку. Тести перевіряють результати запуску, Parquet round-trip та контрольні агрегати; вони не замінюють перевірку реального Spark execution plan.
