# Автоматичні перевірки домашніх завдань модуля 10

Артефакти в `homework/lesson_10_X/`:

- 10.1 `quality_rules.md`
- 10.2 `accepted.csv`, `rejected.csv`
- 10.3 `validator.py`, `test_validator.py`
- 10.4 `etl_test_report.json`
- 10.5 `run_log.json`, `error_log.txt`

Запуск з кореня `Module_10_Data_Quality`:

```bash
python -m pip install -r homework_tests/requirements-dev.txt
python -m pytest homework_tests -v
```

Для уроку 10.3 запусти також власні тести: `python -m pytest homework/lesson_10_3 -v`. Перевірки звіряють контрольні значення та структуру артефактів.
