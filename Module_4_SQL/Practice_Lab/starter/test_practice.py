import json
import os
from datetime import date, datetime
from decimal import Decimal
from pathlib import Path

import psycopg
import pytest

BASE_DIR = Path(__file__).resolve().parent
ANSWERS_DIR = BASE_DIR / "answers"
EXPECTED = json.loads((BASE_DIR / "expected_results.json").read_text(encoding="utf-8"))
DATABASE_URL = os.getenv("DATABASE_URL")


def normalize(value):
    if value is None:
        return "NULL"
    if isinstance(value, datetime):
        return value.isoformat(sep=" ")
    if isinstance(value, date):
        return value.isoformat()
    if isinstance(value, Decimal):
        return format(value, "f")
    return str(value)


def execute_student_query(task_number):
    if not DATABASE_URL:
        pytest.fail(
            "Не задано DATABASE_URL. Створи змінну середовища з адресою "
            "навчальної PostgreSQL та повтори запуск."
        )

    query_path = ANSWERS_DIR / f"task_{task_number:02d}.sql"
    if not query_path.exists():
        pytest.fail(
            f"Не знайдено {query_path.name}. Збережи SQL-запит завдання "
            "у папці answers."
        )

    sql = query_path.read_text(encoding="utf-8").strip()
    if not sql or not sql.rstrip(";").strip():
        pytest.fail(f"{query_path.name} порожній. Додай SELECT-запит.")

    first_keyword = sql.lstrip().split(None, 1)[0].upper()
    if first_keyword not in {"SELECT", "WITH"}:
        pytest.fail("У файлі відповіді має бути SELECT або WITH-запит.")

    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute("SET TRANSACTION READ ONLY")
            cur.execute("SET LOCAL search_path TO practice_sql")
            cur.execute(sql)
            if cur.description is None:
                pytest.fail("Запит має повертати набір рядків.")
            columns = [column.name for column in cur.description]
            rows = [dict(zip(columns, [normalize(v) for v in row])) for row in cur.fetchall()]
            conn.rollback()
            return rows


@pytest.mark.parametrize("task_number", range(1, 45), ids=[f"task_{n:02d}" for n in range(1, 45)])
def test_sql_task(task_number):
    actual = execute_student_query(task_number)
    expected = EXPECTED[f"{task_number:02d}"]
    assert actual == expected, (
        f"Завдання {task_number}: результат не збігається з очікуваним. "
        "Перевір колонки, фільтри, агрегати та порядок рядків."
    )


def test_practice_schema_is_initialized():
    if not DATABASE_URL:
        pytest.fail("Не задано DATABASE_URL.")
    with psycopg.connect(DATABASE_URL) as conn:
        with conn.cursor() as cur:
            cur.execute("SET LOCAL search_path TO practice_sql")
            cur.execute("SELECT COUNT(*) FROM orders")
            assert cur.fetchone()[0] == 12, (
                "У practice_sql.orders очікується 12 навчальних замовлень. "
                "Спочатку виконай starter/practice.sql у DBeaver."
            )
