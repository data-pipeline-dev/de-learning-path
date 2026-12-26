import os
import uuid
from pathlib import Path
import psycopg
from datetime import date
from decimal import Decimal
import pytest

ROOT = Path(__file__).resolve().parent
ANSWERS = ROOT / "answers"
DATABASE_URL = os.getenv("DATABASE_URL")


@pytest.fixture
def db():
    if not DATABASE_URL:
        pytest.skip("Set DATABASE_URL for PostgreSQL integration tests.")
    schema = "pytest_m6_" + uuid.uuid4().hex[:10]
    conn = psycopg.connect(DATABASE_URL)
    conn.autocommit = True
    with conn.cursor() as cur:
        cur.execute(f'CREATE SCHEMA "{schema}"')
    conn.autocommit = False
    try:
        with conn.cursor() as cur:
            cur.execute(f'SET LOCAL search_path TO "{schema}"')
        yield conn, schema
    finally:
        conn.rollback()
        conn.autocommit = True
        with conn.cursor() as cur:
            cur.execute(f'DROP SCHEMA IF EXISTS "{schema}" CASCADE')
        conn.close()


def run_task(conn, task):
    path = ANSWERS / f"task_{task:02d}.sql"
    assert path.exists(), f"Створи answers/{path.name}."
    sql = path.read_text(encoding="utf-8").strip()
    assert sql, f"Файл {path.name} порожній."
    with conn.cursor() as cur:
        cur.execute(sql)
        result = None
        if cur.description:
            result = cur.fetchall()
        conn.commit()
        return result


def test_01_primary_key_rejects_duplicate_and_null(db):
    conn, _ = db
    run_task(conn, 1)
    with conn.cursor() as cur:
        with pytest.raises(psycopg.errors.UniqueViolation):
            cur.execute("INSERT INTO customers(customer_id, customer_name, city) VALUES (2,'Duplicate','Kyiv')")
        conn.rollback()
        with pytest.raises(psycopg.errors.NotNullViolation):
            cur.execute("INSERT INTO customers(customer_id, customer_name, city) VALUES (NULL,'No key','Kyiv')")
        conn.rollback()


def test_02_foreign_key_rejects_unknown_customer(db):
    conn, _ = db
    run_task(conn, 2)
    with conn.cursor() as cur:
        with pytest.raises(psycopg.errors.ForeignKeyViolation):
            cur.execute("INSERT INTO orders(order_id, customer_id, amount) VALUES (999,'C99',80)")
        conn.rollback()


def test_03_normalized_customer_order_model(db):
    conn, _ = db
    result = run_task(conn, 3)
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) FROM customers")
        assert cur.fetchone()[0] == 3
        cur.execute("SELECT COUNT(*) FROM orders")
        assert cur.fetchone()[0] == 5
        cur.execute("SELECT COUNT(*) FROM orders o JOIN customers c USING(customer_id)")
        assert cur.fetchone()[0] == 5


def test_04_many_to_many_uses_composite_key_and_two_foreign_keys(db):
    conn, _ = db
    run_task(conn, 4)
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) FROM customer_tags")
        assert cur.fetchone()[0] == 3
        cur.execute("""
            SELECT COUNT(*) FROM information_schema.table_constraints
            WHERE table_schema = current_schema()
              AND table_name = 'customer_tags'
              AND constraint_type = 'FOREIGN KEY'
        """)
        assert cur.fetchone()[0] == 2
        with pytest.raises(psycopg.errors.UniqueViolation):
            cur.execute("INSERT INTO customer_tags(customer_id, tag_id) VALUES ('C01','T1')")
        conn.rollback()


def test_05_delete_behaviors_are_explicit(db):
    conn, _ = db
    run_task(conn, 5)
    with conn.cursor() as cur:
        cur.execute("""
            SELECT rc.delete_rule, tc.table_name
            FROM information_schema.referential_constraints rc
            JOIN information_schema.table_constraints tc
              ON tc.constraint_schema=rc.constraint_schema
             AND tc.constraint_name=rc.constraint_name
            WHERE rc.constraint_schema=current_schema()
        """)
        rules = {(row[1], row[0]) for row in cur.fetchall()}
    assert any(rule in {"RESTRICT", "NO ACTION"} for _, rule in rules)
    assert any(rule == "SET NULL" for _, rule in rules)


def test_06_date_index_exists_for_1000_orders(db):
    conn, schema = db
    run_task(conn, 6)
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) FROM orders")
        assert cur.fetchone()[0] == 1000
        cur.execute("SELECT indexdef FROM pg_indexes WHERE schemaname=%s AND tablename='orders'", (schema,))
        definitions = " ".join(row[0].lower() for row in cur.fetchall())
        assert "order_date" in definitions


def test_07_composite_index_column_order(db):
    conn, schema = db
    run_task(conn, 7)
    with conn.cursor() as cur:
        cur.execute("SELECT indexdef FROM pg_indexes WHERE schemaname=%s AND tablename='orders'", (schema,))
        definitions = [row[0].lower() for row in cur.fetchall()]
    assert any("customer_id, order_date" in definition.replace('"', "") for definition in definitions)


def test_08_explain_query_returns_a_plan(db):
    conn, _ = db
    result = run_task(conn, 8)
    assert result is not None and len(result) > 0
    assert any("scan" in str(row[0]).lower() for row in result)


def test_09_rollback_restores_original_amount(db):
    conn, _ = db
    run_task(conn, 9)
    with conn.cursor() as cur:
        cur.execute("SELECT amount FROM orders WHERE order_id=101")
        assert cur.fetchone()[0] == 120


def test_10_transfer_commits_both_account_balances(db):
    conn, _ = db
    run_task(conn, 10)
    with conn.cursor() as cur:
        cur.execute("SELECT account_id, balance FROM accounts ORDER BY account_id")
        assert cur.fetchall() == [("A100", Decimal("400.00")), ("B200", Decimal("400.00"))]


def test_11_fact_table_has_order_line_grain(db):
    conn, _ = db
    run_task(conn, 11)
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*), SUM(quantity * unit_price) FROM fact_sales")
        assert cur.fetchone() == (2, Decimal("450.00"))


def test_12_scd2_has_one_current_version(db):
    conn, _ = db
    run_task(conn, 12)
    with conn.cursor() as cur:
        cur.execute("SELECT COUNT(*) FILTER (WHERE is_current), COUNT(*) FROM customer_history WHERE customer_id='C01'")
        assert cur.fetchone() == (1, 2)
        cur.execute("SELECT city, valid_to FROM customer_history WHERE customer_id='C01' AND is_current=false")
        assert cur.fetchone() == ("Kyiv", date(2026, 3, 1))
