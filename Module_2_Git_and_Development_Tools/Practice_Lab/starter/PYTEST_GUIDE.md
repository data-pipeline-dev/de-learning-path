# Автоматична перевірка — модуль 2

## Підготовка
У папці starter створи окремий Git-репозиторій `git-practice`. Не використовуй основний репозиторій курсу. Створи GitHub-репозиторій для практики та додай його як remote `origin`.

Поруч із папкою `git-practice` створи `git-practice-notes.md` і задокументуй виконання всіх 20 вправ.

## Запуск
```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
```

Тести перевіряють фактичний стан локального репозиторію: commits, branches, merge, remote, ignore rules та notes. Не запускай їх у репозиторії курсу.
