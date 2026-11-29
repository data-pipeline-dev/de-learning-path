SELECT * FROM orders_temp WHERE amount > 1000;

-- 2.3
UPDATE orders_review_temp
SET amount = amount * 1.05
RETURNING *;

-- 2.4
SELECT COUNT(*) AS order_count, SUM(amount) AS total_amount
FROM orders_review_temp;

-- CASE 3. FAMILY PAYMENTS MANAGEMENT | family
-- 3.1
CREATE TEMP TABLE payments_work_temp AS
SELECT * FROM payments_temp;

-- 3.2
UPDATE payments_work_temp
SET unit_price = unit_price * 1.10
WHERE unit_price > 0
RETURNING *;

-- 3.3
DELETE FROM payments_work_temp
WHERE amount = 0
RETURNING *;

-- 3.4
SELECT COUNT(*) AS remaining_rows FROM payments_work_temp;

-- CASE 4. PASSENGER DATA MANAGEMENT | flights
-- 4.1
CREATE TEMP TABLE passenger_work_temp AS
SELECT * FROM passenger_temp;

-- Check duplicates. Add the primary key only if this returns no rows.
SELECT id, COUNT(*) AS row_count
FROM passenger_work_temp
GROUP BY id
HAVING COUNT(*) > 1;

ALTER TABLE passenger_work_temp
ADD CONSTRAINT passenger_work_temp_pk PRIMARY KEY (id);

-- 4.2
INSERT INTO passenger_work_temp (id, name)
VALUES (999999, 'Test Passenger')
RETURNING *;

-- 4.3
INSERT INTO passenger_work_temp (id, name)
VALUES (999999, 'Updated Test Passenger')
ON CONFLICT (id)
DO UPDATE SET name = EXCLUDED.name
RETURNING *;

-- 4.4
INSERT INTO passenger_work_temp (id, name)
VALUES (999999, 'Another Test Passenger')
ON CONFLICT (id) DO NOTHING
RETURNING *;

SELECT * FROM passenger_work_temp WHERE id = 999999;

-- 4.5
DELETE FROM passenger_work_temp
WHERE id = 999999
RETURNING *;

-- CASE 5. FLIGHT DATA AND TRANSACTIONS | flights
-- 5.1
CREATE TEMP TABLE trip_work_temp AS
SELECT * FROM trip_temp;

-- 5.2
BEGIN;
SAVEPOINT before_test_operation;

CREATE TEMP TABLE trip_transaction_test AS
SELECT * FROM trip_work_temp WITH NO DATA;

ROLLBACK TO SAVEPOINT before_test_operation;
COMMIT;

-- The CREATE TEMP TABLE statement ran after the SAVEPOINT, so rolling
-- back to the SAVEPOINT cancels that creation. Source flights.trip and
-- trip_work_temp remain unchanged.

-- CASE 6. SCHEDULE DATA MANAGEMENT | schedule
-- 6.1
CREATE TEMP TABLE schedule_work_temp AS
SELECT * FROM schedule_temp;

-- 6.2
SELECT ctid, * FROM schedule_work_temp LIMIT 1;

-- 6.3 Duplicate the first physical row. ctid is not copied as a column.
INSERT INTO schedule_work_temp
SELECT *
FROM schedule_work_temp
WHERE ctid = (SELECT ctid FROM schedule_work_temp LIMIT 1)
RETURNING *;

-- 6.4 Inspect rows and identify the newly inserted row by its ctid.
SELECT ctid, * FROM schedule_work_temp ORDER BY ctid;

-- Replace the placeholder with the ctid of the extra row.
-- Do not run this example as written:
-- DELETE FROM schedule_work_temp WHERE ctid = '(0,0)' RETURNING *;

-- 6.5
SELECT COUNT(*) AS final_row_count FROM schedule_work_temp;

-- CASE 7. DATA QUALITY CHECKS
-- 7.1
SELECT id, COUNT(*) AS row_count
FROM employees_temp
GROUP BY id
HAVING COUNT(*) > 1;

-- 7.2
SELECT id, COUNT(*) AS row_count
FROM passenger_temp
GROUP BY id
HAVING COUNT(*) > 1;

-- 7.3 Duplicate checks matter because PostgreSQL rejects PRIMARY KEY
-- or UNIQUE constraints if duplicate key values already exist.