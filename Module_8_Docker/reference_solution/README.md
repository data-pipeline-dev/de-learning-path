# Dockerized Python ETL — reference solution

## Project files

- `Dockerfile` — builds the Python ETL image.
- `compose.yaml` — starts PostgreSQL and ETL services.
- `sql/init.sql` — creates an isolated `etl_training` schema.
- `src/main.py` — validates CSV input and upserts accepted orders.
- `.env.example` — template for local PostgreSQL credentials.

Copy the two CSV files from the sibling `../starter/` folder into `data/raw/`:

- `../starter/orders.csv` → `data/raw/orders.csv`
- `../starter/customers.csv` → `data/raw/customers.csv`

Copy `.env.example` to `.env` and set a local password.

## Run

```bash
docker compose config
docker compose up --build
```

The ETL container waits until PostgreSQL passes its healthcheck, runs the pipeline, writes output files to the host-mounted `data/` and `logs/` folders, then exits.

To run the ETL again against the same database:

```bash
docker compose run --rm etl
```

## Inspect

```bash
docker compose ps
docker compose logs etl
docker compose exec db psql -U etl_user -d etl_db -c "SELECT COUNT(*), COUNT(DISTINCT order_id), SUM(amount) FROM etl_training.orders;"
```

## Stop

```bash
docker compose down
```

The named volume is preserved by `docker compose down`. Do not add `-v` unless you intentionally want to delete the local database volume.

## Expected result

- 8 received rows
- 6 accepted rows
- 2 rejected rows
- accepted amount: 3,990.00
- first ETL run: 6 inserted, 0 updated
- second ETL run: 0 inserted, 6 updated
- target table: 6 unique order IDs
