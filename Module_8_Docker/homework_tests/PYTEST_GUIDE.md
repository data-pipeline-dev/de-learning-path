# Автоматичні перевірки домашніх завдань модуля 8

Збережи результати у `homework/lesson_8_X/`:

- 8.1 `decision.md`
- 8.2 `docker_architecture.md`
- 8.3 `command_results.txt`
- 8.4 `Dockerfile`, `main.py`, `.dockerignore`
- 8.5 `persistence_check.md`
- 8.6 `compose.yaml`, `.env.example`, `.gitignore`
- 8.7 повний проєкт `docker-etl/` та `reports/reconciliation.json`

Запуск із папки `Module_8_Docker`:

```bash
python -m pip install -r homework_tests/requirements-dev.txt
python -m pytest homework_tests -v
```

Тести перевіряють конфігурації та контрольні результати. Реальну працездатність контейнерів, healthcheck, мережі й volume підтверджуй командами Docker із завдання.
