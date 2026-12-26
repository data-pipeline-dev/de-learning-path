# Автоматична перевірка — модуль 5

## Підготовка
Відкрий папку `starter` як проєкт у PyCharm та виконай:

```bash
python -m pip install -r requirements-dev.txt
```

## Запуск усіх перевірок
```bash
python -m pytest -v
```

## Запуск одного завдання
```bash
python -m pytest -v test_practice.py::test_03_valid_paid_revenue
```

Реалізуй відповідну функцію `task_01` ... `task_15` у `practice.py`. Не змінюй тестові дані та тести. Кожна функція має повертати результат і не змінювати вхідні DataFrame, якщо умова прямо не вимагає іншого.
