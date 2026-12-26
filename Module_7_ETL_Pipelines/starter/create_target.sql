-- Run this script only in your dedicated training database.
-- It creates an isolated schema and does not modify the source company schema.

CREATE SCHEMA IF NOT EXISTS etl_training;

CREATE TABLE IF NOT EXISTS etl_training.orders_staging (
    order_id INTEGER PRIMARY KEY,
    customer_id VARCHAR(10) NOT NULL,
    customer_name VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL,
    amount NUMERIC(12,2) NOT NULL CHECK (amount > 0),
    status VARCHAR(20) NOT NULL CHECK (status IN ('paid', 'pending'))
);

CREATE TABLE IF NOT EXISTS etl_training.orders (
    order_id INTEGER PRIMARY KEY,
    customer_id VARCHAR(10) NOT NULL,
    customer_name VARCHAR(100) NOT NULL,
    city VARCHAR(100) NOT NULL,
    amount NUMERIC(12,2) NOT NULL CHECK (amount > 0),
    status VARCHAR(20) NOT NULL CHECK (status IN ('paid', 'pending')),
    loaded_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);
