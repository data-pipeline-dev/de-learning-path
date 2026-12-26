# Автоматична перевірка домашніх завдань модуля 5

## Структура проєкту
Створи папку `homework` та окремий проєкт для кожного уроку:

- `homework/lesson_5_1/main.py`
- ...
- `homework/lesson_5_7/main.py`

Точні вхідні файли розміщені в `homework_starter`. Тести копіюють їх у відповідний проєкт перед запуском, не перезаписуючи твій `main.py`.

## Встановлення
```bash
python -m pip install -r homework_tests/requirements-dev.txt
```

## Запуск усіх 7 перевірок
```bash
python -m pytest homework_tests -v
```

## Запуск одного уроку
```bash
python -m pytest homework_tests/test_homework.py -k 5_4 -v
```

Тести запускають твій скрипт у відповідній папці, перевіряють створені CSV/JSON, кількість прийнятих і відхилених записів, суми, дедуплікацію та логування.
