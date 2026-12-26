# Автоматична перевірка — модуль 9 (Apache Spark)

## Встановлення
Потрібні сумісні Java та PySpark. У середовищі, де вже налаштовано Spark, встанови:
```bash
python -m pip install -r requirements-dev.txt
```

## Запуск
```bash
python -m pytest -v
```

Тести перевіряють 12 сценаріїв: масштаб, lazy evaluation, actions, shuffle, SparkSession, partitions, Parquet, обмежений preview, skew, broadcast join і явну схему CSV.

Spark-тести запускають локальний SparkSession і використовують тимчасові каталоги pytest. Якщо PySpark відсутній, модуль тестів буде позначено як skipped.
