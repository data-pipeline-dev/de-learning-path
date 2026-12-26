# Final Data Engineering Project — reference solution

This local learning environment uses two PostgreSQL services: one for Airflow metadata and one for business data. The pipeline copies immutable starter files to Raw, validates and transforms them with Python/Pandas, loads accepted records to PostgreSQL, runs quality checks, creates a local Spark aggregate and writes Parquet.

## 1. Prepare files

The Compose project mounts the sibling `../starter/` directory read-only at `/opt/airflow/starter`. Do not copy or edit the starter files. Copy `.env.example` to `.env` and set separate passwords for the Airflow metadata database, Airflow admin user and business database. Use alphanumeric passwords for the two database passwords, or URL-encode special characters in the metadata connection string.

Generate a Fernet key for this local environment, for example with Python after installing the cryptography package:

```python
from cryptography.fernet import Fernet
print(Fernet.generate_key().decode())
```

Put the generated value into `AIRFLOW_FERNET_KEY` in `.env`. Replace the sample webserver secret with a long random value. The example values are for local development only.

## 2. Build and start

From the `reference_solution` directory:

```bash
docker compose config
docker compose up --build
```

Wait for Airflow Webserver and Scheduler to start. Open http://localhost:8080 and sign in with the admin credentials from `.env`.

## 3. Create the Airflow connection

In Airflow UI, open Admin → Connections and add:

- Connection Id: `postgres_training`
- Connection Type: Postgres
- Host: `business-db`
- Schema: `etl_db`
- Login: `etl_user`
- Password: value of `ETL_DB_PASSWORD` in `.env`
- Port: `5432`

The business database schema and tables are created by `sql/init_business_db.sql` on first initialization of its empty volume.

## 4. Run the DAG

Activate `orders_final_pipeline` and trigger a manual run. The DAG executes:

Extract → Validate → Transform → Load → Quality Check → Spark Mart → Report.

The DAG uses LocalExecutor. XCom carries only paths and small metadata dictionaries, never full DataFrames.

## 5. Expected results

- 8 input orders
- 6 accepted
- 2 rejected
- accepted amount: 3,990.00
- target table: 6 unique order IDs
- Spark output: Parquet aggregate by month, city and status
- repeated DAG run: same target row count, no duplicate business keys

## 6. Tests and inspection

From the reference solution root, install the Python test dependencies and run `pytest -q`. The unit test checks the deterministic extraction, validation and transformation results.

Inspect PostgreSQL and Airflow logs:

```bash
docker compose exec business-db psql -U etl_user -d etl_db -c "SELECT COUNT(*), COUNT(DISTINCT order_id), SUM(amount) FROM etl_training.orders;"
docker compose logs airflow-scheduler
```

The Parquet output and reports are written to the mounted `data/` directory.

## 7. Stop safely

```bash
docker compose down
```

This preserves both named volumes. Do not add `-v` unless you intentionally want to delete Airflow metadata and business data.
