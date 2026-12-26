import os
import uuid
import pytest
import psycopg


@pytest.fixture
def db_schema():
    url = os.getenv("DATABASE_URL")
    if not url:
        pytest.skip("Set DATABASE_URL to enable PostgreSQL integration tests.")
    schema = "pytest_quality_" + uuid.uuid4().hex[:10]
    conn = psycopg.connect(url)
    conn.autocommit = True
    with conn.cursor() as cur:
        cur.execute(f'CREATE SCHEMA "{schema}"')
    conn.autocommit = False
    try:
        yield conn, schema
    finally:
        conn.rollback()
        conn.autocommit = True
        with conn.cursor() as cur:
            cur.execute(f'DROP SCHEMA IF EXISTS "{schema}" CASCADE')
        conn.close()
