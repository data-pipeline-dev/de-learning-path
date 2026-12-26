# Автоматична перевірка — модуль 8 (Docker)

## Встановлення
```bash
python -m pip install -r requirements-dev.txt
```

## Запуск
```bash
python -m pytest -v
```

Перевірки аналізують `compose.yaml`, `Dockerfile`, `.dockerignore` та `.gitignore`: named volume, service DNS, порядок build layers, secrets, healthcheck, порти й мережі.

Ці тести перевіряють конфігурацію, але не замінюють реальний запуск контейнерів. Для завдань про логи, збереження даних після пересоздання та мережеве підключення додатково виконай команди, зазначені в умовах, і зафіксуй результат.
