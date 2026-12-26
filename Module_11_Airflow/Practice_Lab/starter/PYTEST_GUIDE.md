# Автоматична перевірка — модуль 11 (Apache Airflow)

Тести перевіряють DAG-структуру, залежності, паралельні tasks, catchup, retries, XCom payload, Connection ID, Sensor, quality gate та shared volume.

## Запуск
Запускай pytest у Python-середовищі з тією самою версією Airflow, що використовується в Docker Compose. Якщо pytest запускається всередині контейнера, переконайся, що папка starter доступна через volume.

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

Для перевірки metadata database потрібен активний Airflow CLI та налаштоване підключення до metadata DB. Якщо Airflow не встановлений у поточному середовищі, набір тестів буде skipped.

Операційні перевірки UI та поведінки worker виконуй також у локальному Airflow середовищі, як зазначено в умовах.
