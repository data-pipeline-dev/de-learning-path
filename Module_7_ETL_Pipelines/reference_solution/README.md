# Orders ETL — reference solution

## 1. Prepare the project

Copy the two CSV files from the sibling `../starter/` folder into:

- `data/raw/orders.csv`
- `data/raw/customers.csv`

Create the folders `data/raw`, `data/processed`, `data/rejected`, `logs`, and `reports`.

## 2. Install dependencies

```bash
python -m venv .venv
pip install -r requirements.txt
```

Activate the virtual environment using the command for your operating system.

## 3. Prepare PostgreSQL

Create a dedicated local training database. Run `sql/create_target.sql` in that database using DBeaver. The script creates schema `etl_training`; it does not modify `company`.

Copy `.env.example` to `.env` and fill in the local connection values. Never commit `.env`.

## 4. Run

From the reference solution root:

```bash
python -m src.main
```

## 5. Test

```bash
pytest -q
```

## 6. Expected result

- 8 received rows
- 6 accepted rows
- 2 rejected rows
- accepted amount: 3,990.00
- first load: 6 inserted, 0 updated
- second load: 0 inserted, 6 updated
- target contains 6 unique order IDs

The two rejected rows are the non-numeric amount and the negative amount.
