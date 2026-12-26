CREATE SCHEMA IF NOT EXISTS airflow_training;

CREATE TABLE IF NOT EXISTS airflow_training.orders (
    order_id INTEGER PRIMARY KEY,
    customer_id TEXT NOT NULL,
    customer_name TEXT NOT NULL,
    city TEXT NOT NULL,
    amount NUMERIC(12,2) NOT NULL CHECK (amount > 0),
    status TEXT NOT NULL CHECK (status IN ('paid', 'pending', 'failed'))
);
