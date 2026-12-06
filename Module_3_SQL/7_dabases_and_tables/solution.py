-- ============================================================
-- MODULE 7 | PRACTICAL WORK
-- SOLUTIONS
-- DBMS: PostgreSQL
-- ============================================================


-- ============================================================
-- CASE 1. EMPLOYEE DATA STRUCTURE
-- ============================================================

-- 1. Create an empty temporary table.

CREATE TEMP TABLE tmp_employee_data AS
SELECT
    id,
    department_id,
    salary
FROM company.employees
WHERE 1=2;

-- 2. Add constraints.

ALTER TABLE tmp_employee_data
    ALTER COLUMN department_id SET NOT NULL,
    ALTER COLUMN salary SET NOT NULL;

ALTER TABLE tmp_employee_data
    ADD CONSTRAINT pk_tmp_employee_data
        PRIMARY KEY (id),
    ADD CONSTRAINT chk_tmp_employee_salary
        CHECK (salary >= 0);

-- 3. Insert data from the original table.

INSERT INTO tmp_employee_data (
    id,
    department_id,
    salary
)
SELECT
    id,
    department_id,
    salary
FROM company.employees
WHERE department_id IS NOT NULL
  AND salary IS NOT NULL;

-- 4. Create an index.

CREATE INDEX idx_tmp_employee_department
ON tmp_employee_data(department_id);

-- 5. Create a temporary view.

CREATE TEMP VIEW tmp_department_salary AS
SELECT
    department_id,
    COUNT(*) AS employee_count,
    ROUND(AVG(salary), 2) AS average_salary,
    MIN(salary) AS minimum_salary,
    MAX(salary) AS maximum_salary
FROM tmp_employee_data
GROUP BY department_id;

-- 6. Retrieve departments with at least two employees.

SELECT *
FROM tmp_department_salary
WHERE employee_count >= 2
ORDER BY average_salary DESC;


-- ============================================================
-- CASE 2. FAMILY PAYMENT DATA MANAGEMENT
-- ============================================================

-- 1. Create an empty temporary table.

CREATE TEMP TABLE tmp_family_payments AS
SELECT
    family_member,
    date AS payment_date,
    amount,
    unit_price
FROM family.payments
WHERE 1=2;

-- 2. Add constraints.

ALTER TABLE tmp_family_payments
    ALTER COLUMN family_member SET NOT NULL,
    ALTER COLUMN payment_date SET NOT NULL;

ALTER TABLE tmp_family_payments
    ADD CONSTRAINT chk_tmp_payment_amount
        CHECK (amount >= 0),
    ADD CONSTRAINT chk_tmp_payment_unit_price
        CHECK (unit_price >= 0);

-- 3. Insert data.

INSERT INTO tmp_family_payments (
    family_member,
    payment_date,
    amount,
    unit_price
)
SELECT
    family_member,
    date,
    amount,
    unit_price
FROM family.payments;

-- 4. Create another temporary table for deletion practice.

CREATE TEMP TABLE tmp_family_payments_work AS
SELECT *
FROM tmp_family_payments;

-- 5. Delete records where amount = 0.

DELETE FROM tmp_family_payments_work
WHERE amount = 0;

-- Check the number of remaining records.

SELECT COUNT(*) AS remaining_records
FROM tmp_family_payments_work;

-- 6. Remove all remaining records.

TRUNCATE TABLE tmp_family_payments_work;

-- Check that the table is empty.

SELECT COUNT(*) AS remaining_records
FROM tmp_family_payments_work;


-- ============================================================
-- CASE 3. FLIGHT ROUTES AND DATABASE OBJECTS
-- ============================================================

-- 1. Create an empty temporary table.

CREATE TEMP TABLE tmp_flight_data AS
SELECT
    id,
    town_from,
    town_to,
    time_out,
    time_in
FROM flights.trip
WHERE 1=2;

-- 2. Copy data into the temporary table.

INSERT INTO tmp_flight_data (
    id,
    town_from,
    town_to,
    time_out,
    time_in
)
SELECT
    id,
    town_from,
    town_to,
    time_out,
    time_in
FROM flights.trip;

-- 3. Create an index on the departure town.

CREATE INDEX idx_tmp_flight_town_from
ON tmp_flight_data(town_from);

-- 4. Create a temporary view.

CREATE TEMP VIEW tmp_flight_routes AS
SELECT
    id,
    town_from,
    town_to,
    time_out,
    time_in
FROM tmp_flight_data;

-- 5. Calculate the number of trips by departure town.

SELECT
    town_from,
    COUNT(*) AS trip_count
FROM tmp_flight_routes
GROUP BY town_from
ORDER BY trip_count DESC;

-- 6. Explore table structures in the four schemas.

SELECT
    table_schema,
    table_name,
    column_name,
    data_type,
    is_nullable
FROM information_schema.columns
WHERE table_schema IN (
    'company',
    'family',
    'flights',
    'schedule'
)
ORDER BY
    table_schema,
    table_name,
    ordinal_position;

-- 7. Retrieve the list of tables in the four schemas.

SELECT
    table_schema,
    table_name
FROM information_schema.tables
WHERE table_schema IN (
    'company',
    'family',
    'flights',
    'schedule'
)
AND table_type = 'BASE TABLE'
ORDER BY
    table_schema,
    table_name;