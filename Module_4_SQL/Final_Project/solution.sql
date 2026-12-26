-- Final Project: Company Sales Data Pipeline
-- Source schemas are created by DB creation/company.sql.
-- This script creates only the capstone schema and its staging table.
-- Do not modify the original company tables.

CREATE SCHEMA IF NOT EXISTS capstone;

DROP TABLE IF EXISTS capstone.orders_stage;

CREATE TABLE capstone.orders_stage (
    id INTEGER PRIMARY KEY,
    customer_id INTEGER NOT NULL
        REFERENCES company.customers(id),
    employee_id INTEGER NOT NULL
        REFERENCES company.employees(id),
    amount NUMERIC(12, 2) NOT NULL
        CHECK (amount >= 0),
    created_at TIMESTAMP NOT NULL
);

-- Import data/processed/clean_orders.csv into capstone.orders_stage
-- using DBeaver's CSV import wizard. Map columns in this order:
-- id, customer_id, employee_id, amount, created_at.

-- 1. Load control: 10 rows, 10 unique IDs, total amount 16270.00.
SELECT
    COUNT(*) AS row_count,
    COUNT(DISTINCT id) AS unique_orders,
    SUM(amount) AS total_amount
FROM capstone.orders_stage;

-- 2. Sales by employee and department.
SELECT
    e.id AS employee_id,
    e.name AS employee_name,
    d.name AS department_name,
    COUNT(o.id) AS order_count,
    SUM(o.amount) AS total_sales,
    ROUND(AVG(o.amount), 2) AS average_order
FROM capstone.orders_stage AS o
JOIN company.employees AS e
    ON e.id = o.employee_id
JOIN company.departments AS d
    ON d.id = e.department_id
GROUP BY e.id, e.name, d.name
ORDER BY total_sales DESC, e.name;

-- 3. Sales by department.
SELECT
    d.id AS department_id,
    d.name AS department_name,
    COUNT(o.id) AS order_count,
    SUM(o.amount) AS total_sales
FROM capstone.orders_stage AS o
JOIN company.employees AS e
    ON e.id = o.employee_id
JOIN company.departments AS d
    ON d.id = e.department_id
GROUP BY d.id, d.name
ORDER BY total_sales DESC;

-- 4. Sales by customer.
SELECT
    c.id AS customer_id,
    c.name AS customer_name,
    COUNT(o.id) AS order_count,
    SUM(o.amount) AS total_spending
FROM capstone.orders_stage AS o
JOIN company.customers AS c
    ON c.id = o.customer_id
GROUP BY c.id, c.name
ORDER BY total_spending DESC, c.name;

-- 5. Rank employees by sales inside each department.
WITH employee_sales AS (
    SELECT
        e.id AS employee_id,
        e.name AS employee_name,
        e.department_id,
        d.name AS department_name,
        SUM(o.amount) AS total_sales
    FROM capstone.orders_stage AS o
    JOIN company.employees AS e
        ON e.id = o.employee_id
    JOIN company.departments AS d
        ON d.id = e.department_id
    GROUP BY e.id, e.name, e.department_id, d.name
)
SELECT
    department_name,
    employee_name,
    total_sales,
    DENSE_RANK() OVER (
        PARTITION BY department_id
        ORDER BY total_sales DESC
    ) AS department_sales_rank
FROM employee_sales
ORDER BY department_name, department_sales_rank, employee_name;

-- 6. Referential-integrity check. Expected result: 0.
SELECT COUNT(*) AS rows_without_reference
FROM capstone.orders_stage AS o
LEFT JOIN company.customers AS c
    ON c.id = o.customer_id
LEFT JOIN company.employees AS e
    ON e.id = o.employee_id
WHERE c.id IS NULL OR e.id IS NULL;
