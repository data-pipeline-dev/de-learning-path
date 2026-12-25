-- MODULE 5 | DATA MANIPULATION (DML) | COMPLETE SOLUTIONS
-- PostgreSQL
-- First execute the preparation block in task.sql.
-- Run this file in the SAME DBeaver connection.
-- All data modifications target TEMP tables only.


-- ============================================================
-- CASE 1. EMPLOYEE COMPENSATION AND PERFORMANCE REVIEW
-- ============================================================

-- Task 1.1
INSERT INTO employees_temp (id, department_id, salary)
VALUES
    (99001, 1, 4500),
    (99002, 2, 5200),
    (99003, 1, 6100);

-- Task 1.2
UPDATE employees_temp
SET salary = salary * 1.07
WHERE department_id = 1
  AND salary < (
      SELECT AVG(salary)
      FROM employees_temp
      WHERE department_id = 1
  );

-- Task 1.3
CREATE TEMP TABLE employee_sales_temp AS
SELECT
    employee_id,
    COUNT(*) AS order_count,
    SUM(amount) AS total_sales,
    AVG(amount) AS average_order
FROM orders_temp
GROUP BY employee_id
HAVING COUNT(*) >= 5;

-- Task 1.4
UPDATE employees_temp AS e
SET salary = CASE
    WHEN s.total_sales > (
        SELECT AVG(total_sales)
        FROM employee_sales_temp
    )
    THEN e.salary * 1.08
    ELSE e.salary * 1.03
END
FROM employee_sales_temp AS s
WHERE e.id = s.employee_id
  AND s.total_sales > 0;

-- Task 1.5
CREATE TEMP TABLE department_salary_temp AS
SELECT
    department_id,
    COUNT(*) AS employee_count,
    AVG(salary) AS average_salary,
    MAX(salary) AS max_salary
FROM employees_temp
GROUP BY department_id;

-- Task 1.6
UPDATE employees_temp AS e
SET salary = e.salary * 1.02
FROM department_salary_temp AS d
WHERE e.department_id = d.department_id
  AND d.employee_count >= 3
  AND e.salary < d.average_salary;

-- Task 1.7
DELETE FROM employees_temp
WHERE id IN (99001, 99002, 99003)
  AND salary < 5000;

-- Task 1.8
SELECT
    department_id,
    COUNT(*) AS employee_count,
    ROUND(AVG(salary), 2) AS average_salary,
    MIN(salary) AS minimum_salary,
    MAX(salary) AS maximum_salary
FROM employees_temp
GROUP BY department_id
ORDER BY average_salary DESC;


-- ============================================================
-- CASE 2. ORDER DATA QUALITY AND ENRICHMENT
-- ============================================================

-- Task 2.1
CREATE TEMP TABLE high_value_orders_temp AS
SELECT *
FROM orders_temp
WITH NO DATA;

-- Task 2.2
INSERT INTO high_value_orders_temp (
    employee_id,
    customer_id,
    amount,
    created_at
)
SELECT
    employee_id,
    customer_id,
    amount,
    created_at
FROM orders_temp
WHERE amount > (
    SELECT AVG(amount)
    FROM orders_temp
);

-- Task 2.3
CREATE TEMP TABLE employee_order_metrics_temp AS
SELECT
    employee_id,
    COUNT(*) AS order_count,
    SUM(amount) AS total_amount,
    AVG(amount) AS average_amount
FROM orders_temp
GROUP BY employee_id
HAVING COUNT(*) >= 3;

-- Task 2.4
UPDATE orders_temp AS o
SET amount = o.amount * 1.05
FROM employee_order_metrics_temp AS m
WHERE o.employee_id = m.employee_id
  AND m.total_amount > (
      SELECT AVG(total_amount)
      FROM employee_order_metrics_temp
  );

-- Task 2.5
INSERT INTO orders_temp (
    employee_id,
    customer_id,
    amount,
    created_at
)
VALUES
    (99001, 99001, 150, TIMESTAMP '2024-02-01 09:00:00'),
    (99002, 99002, 250, TIMESTAMP '2024-02-02 10:00:00');

-- Task 2.6
CREATE TEMP TABLE test_orders_temp AS
SELECT *
FROM orders_temp
WHERE (employee_id, customer_id, amount, created_at) IN (
    (99001, 99001, 150, TIMESTAMP '2024-02-01 09:00:00'),
    (99002, 99002, 250, TIMESTAMP '2024-02-02 10:00:00')
);

-- Task 2.7
DELETE FROM orders_temp AS o
USING test_orders_temp AS t
WHERE o.employee_id = t.employee_id
  AND o.customer_id = t.customer_id
  AND o.amount = t.amount
  AND o.created_at = t.created_at;

-- Task 2.8
SELECT
    COUNT(*) AS order_count,
    COUNT(DISTINCT employee_id) AS distinct_employee_count,
    ROUND(SUM(amount), 2) AS total_amount,
    ROUND(AVG(amount), 2) AS average_amount,
    MIN(amount) AS minimum_amount,
    MAX(amount) AS maximum_amount
FROM high_value_orders_temp;


-- ============================================================
-- CASE 3. FAMILY PAYMENT REVIEW
-- ============================================================

-- Task 3.1
CREATE TEMP TABLE family_member_payment_metrics_temp AS
SELECT
    family_member,
    COUNT(*) AS payment_count,
    SUM(amount) AS total_quantity,
    SUM(amount * unit_price) AS total_value,
    AVG(unit_price) AS average_unit_price
FROM payments_temp
GROUP BY family_member
HAVING COUNT(*) >= 2;

-- Task 3.2
UPDATE payments_temp AS p
SET unit_price = p.unit_price * 1.05
FROM familymembers_temp AS f
WHERE p.family_member = f.member_id
  AND f.status IS NOT NULL;

-- Task 3.3
UPDATE payments_temp AS p
SET unit_price = p.unit_price * 1.03
FROM family_member_payment_metrics_temp AS m
WHERE p.family_member = m.family_member
  AND m.total_value > (
      SELECT AVG(total_value)
      FROM family_member_payment_metrics_temp
  );

-- Task 3.4
INSERT INTO payments_temp (family_member, date, amount, unit_price)
VALUES (99001, DATE '2024-03-01', 2, 125);

-- Task 3.5
DELETE FROM payments_temp
WHERE family_member = 99001
  AND date = DATE '2024-03-01'
  AND amount = 2
  AND unit_price = 125;

-- Task 3.6
SELECT
    f.member_id,
    f.member_name,
    COUNT(p.date) AS payment_count,
    COALESCE(SUM(p.amount * p.unit_price), 0) AS total_value
FROM familymembers_temp AS f
LEFT JOIN payments_temp AS p
    ON p.family_member = f.member_id
GROUP BY f.member_id, f.member_name
ORDER BY total_value DESC;


-- ============================================================
-- CASE 4. PASSENGER DATA CLEANUP AND ENRICHMENT
-- ============================================================

-- Task 4.1
CREATE TEMP TABLE passenger_trip_metrics_temp AS
SELECT
    passenger,
    COUNT(*) AS trip_count
FROM pass_in_trip_temp
GROUP BY passenger;

-- Task 4.2
UPDATE passenger_temp AS p
SET name = p.name || ' [frequent]'
FROM passenger_trip_metrics_temp AS m
WHERE p.id = m.passenger
  AND m.trip_count > 1
  AND p.name NOT LIKE '% [frequent]';

-- Task 4.3
CREATE TEMP TABLE frequent_passengers_temp AS
SELECT
    p.id AS passenger_id,
    p.name AS passenger_name,
    m.trip_count
FROM passenger_temp AS p
JOIN passenger_trip_metrics_temp AS m
    ON m.passenger = p.id
WHERE m.trip_count > 1;

-- Task 4.4
CREATE TEMP TABLE passenger_copy_temp AS
SELECT *
FROM passenger_temp
WITH NO DATA;

-- Task 4.5
INSERT INTO passenger_copy_temp (id, name)
SELECT p.id, p.name
FROM passenger_temp AS p
JOIN frequent_passengers_temp AS f
    ON f.passenger_id = p.id
WHERE p.name ILIKE '%a%';

-- Task 4.6
INSERT INTO passenger_temp (id, name)
VALUES (99001, 'Temporary Passenger');

UPDATE passenger_temp
SET name = 'Temporary Passenger - Reviewed'
WHERE id = 99001;

-- Task 4.7
DELETE FROM passenger_temp
WHERE id = 99001;

-- Task 4.8
SELECT *
FROM frequent_passengers_temp
ORDER BY trip_count DESC, passenger_id;

SELECT *
FROM passenger_copy_temp
ORDER BY id;


-- ============================================================
-- CASE 5. FLIGHT ACTIVITY CLEANUP
-- ============================================================

-- Task 5.1
CREATE TEMP TABLE frequent_passenger_ids_temp AS
SELECT
    passenger,
    COUNT(*) AS trip_count
FROM pass_in_trip_temp
GROUP BY passenger
HAVING COUNT(*) > 1;

-- Task 5.2
CREATE TEMP TABLE pass_in_trip_review_temp AS
SELECT *
FROM pass_in_trip_temp;

-- Task 5.3
DELETE FROM pass_in_trip_review_temp AS pit
USING frequent_passenger_ids_temp AS f
WHERE pit.passenger = f.passenger;

-- Task 5.4
SELECT
    (SELECT COUNT(*) FROM pass_in_trip_temp) AS original_temp_row_count,
    (SELECT COUNT(*) FROM pass_in_trip_review_temp) AS filtered_temp_row_count;


-- END OF SOLUTIONS