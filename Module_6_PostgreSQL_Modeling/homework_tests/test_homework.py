from pathlib import Path
import csv
import re
import pytest

ROOT = Path(__file__).resolve().parents[1]
SUBMISSIONS = ROOT / "homework"

def read_text(folder, filename):
    path = SUBMISSIONS / folder / filename
    assert path.exists(), f"Не знайдено {path.relative_to(ROOT)}"
    text = path.read_text(encoding="utf-8").strip()
    assert text, f"{path.name} порожній"
    return text

def test_6_1_schema_inventory_exports():
    folder = "lesson_6_1"
    columns = SUBMISSIONS / folder / "columns.csv"
    constraints = SUBMISSIONS / folder / "constraints.csv"
    assert columns.exists(), "Збережи результат information_schema.columns у columns.csv"
    assert constraints.exists(), "Збережи результат обмежень у constraints.csv"
    with columns.open(encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    assert rows, "columns.csv не містить рядків"
    names = {r.get("table_name", "").lower() for r in rows}
    assert {"departments", "employees", "customers", "orders", "logins"} <= names
    assert {"table_name", "column_name", "data_type", "is_nullable"} <= set(rows[0])
    with constraints.open(encoding="utf-8-sig", newline="") as f:
        crows = list(csv.DictReader(f))
    assert crows, "constraints.csv не містить рядків"
    types = {r.get("constraint_type", "").upper() for r in crows}
    assert {"PRIMARY KEY", "FOREIGN KEY"} <= types
    answer = read_text(folder, "answer.md").lower()
    for variants in (("numeric", "грош"), ("timestamp", "час"), ("primary key", "первинний ключ"), ("foreign key", "зовнішній ключ"), ("check", "перевір")):
        assert any(term in answer for term in variants), f"У answer.md поясни {variants[0]}"

def test_6_2_er_model_covers_entities_keys_and_relationships():
    text = read_text("lesson_6_2", "er_model.md").lower()
    for entity in ("departments", "employees", "customers", "orders", "logins"):
        assert entity in text, f"ER-опис не містить {entity}"
    for variants in (("primary key", "первинний ключ"), ("foreign key", "зовнішній ключ"), ("1:n", "1 до багатьох"), ("restrict", "обмеж"), ("cascade", "каскад"), ("set null", "set null")):
        assert any(term in text for term in variants), f"ER-опис має пояснювати {variants[0]}"
    assert "manager_id" in text, "Додай рекурсивний зв'язок employees.manager_id"

def test_6_3_normalized_schema_has_four_related_tables():
    sql = read_text("lesson_6_3", "normalized_schema.sql").lower()
    for table in ("customers_norm", "products_norm", "orders_norm", "order_items_norm"):
        assert re.search(r"create\s+table\s+(?:if\s+not\s+exists\s+)?"+table+r"\b", sql), f"Не створено {table}"
    assert sql.count("primary key") >= 4
    assert sql.count("references") >= 3
    assert "check" in sql and "quantity" in sql and "unit_price" in sql

def test_6_4_transaction_script_demonstrates_rollback_and_index():
    sql = read_text("lesson_6_4", "transaction.sql").lower()
    for term in ("create temp table", "begin", "update", "rollback", "create index", "explain"):
        assert term in sql, f"transaction.sql має містити {term}"
    assert "employee_test" in sql
    assert "50000" in sql

def test_6_5_query_plan_evidence_is_complete():
    text = read_text("lesson_6_5", "query_plans.txt").lower()
    for term in ("scan", "estimated", "actual", "cost", "rows"):
        assert term in text, f"У query_plans.txt не знайдено {term}"
    assert "created_at" in text and "employee_id" in text

def test_6_6_star_schema_sql_has_fact_dimensions_and_aggregation():
    sql = read_text("lesson_6_6", "analytics_model.sql").lower()
    for table in ("dim_customer", "dim_department", "dim_employee", "dim_date", "fact_orders"):
        assert table in sql, f"Не знайдено {table}"
    assert sql.count("references") >= 4
    assert "create schema" in sql
    assert "sum(" in sql and "count(" in sql and "group by" in sql
    assert "amount" in sql and "date_key" in sql
