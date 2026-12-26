# Автоматична перевірка домашніх завдань модуля 6

## Структура робіт

Збережи результати в папках нижче (створи їх самостійно):

- `homework/lesson_6_1/columns.csv`, `constraints.csv`, `answer.md`
- `homework/lesson_6_2/er_model.md`
- `homework/lesson_6_3/normalized_schema.sql`
- `homework/lesson_6_4/transaction.sql`
- `homework/lesson_6_5/query_plans.txt`
- `homework/lesson_6_6/analytics_model.sql`

## Запуск

Відкрий термінал PyCharm у папці `Module_6_PostgreSQL_Modeling`:

```bash
python -m pip install -r homework_tests/requirements-dev.txt
python -m pytest homework_tests -v
```

Тести перевіряють наявність артефактів і ключові структурні вимоги. Вони не оцінюють якість довільного текстового пояснення та не замінюють самостійну перевірку SQL у PostgreSQL.
