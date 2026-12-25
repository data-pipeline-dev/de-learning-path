-- MODULE 5 | DATA MANIPULATION (DML) | TASKS
-- PostgreSQL | Run setup and solutions in the same DBeaver connection.
-- All DML is performed on TEMP tables only.

-- ============================================================
-- 0. PREPARATION
-- ============================================================

-- COMPANY: source employee_id is renamed to id to match the tasks.
CREATE TEMP TABLE employees_temp AS
SELECT employee_id AS id, department_id, salary
FROM company.employees;

CREATE TEMP TABLE orders_temp AS
SELECT employee_id, customer_id, amount, created_at
FROM company.orders;

-- FAMILY
CREATE TEMP TABLE familymembers_temp AS
SELECT member_id, member_name, status
FROM family.familymembers;

CREATE TEMP TABLE payments_temp AS
SELECT family_member, date, amount, unit_price
FROM family.payments;

-- FLIGHTS
CREATE TEMP TABLE passenger_temp AS
SELECT id, name
FROM flights.passenger;

CREATE TEMP TABLE pass_in_trip_temp AS
SELECT passenger, trip
FROM flights.pass_in_trip;


-- ============================================================
-- CASE 1. EMPLOYEE COMPENSATION AND PERFORMANCE REVIEW
-- Schema: company
-- ============================================================

-- Task 1.1: Add three test employees in one INSERT:
-- (id, department_id, salary):
-- (99001, 1, 4500), (99002, 2, 5200), (99003, 1, 6100).

-- Task 1.2: Increase salary by 7% for department 1 employees
-- whose salary is below the current average salary of department 1.
-- Use a subquery in WHERE.

-- Task 1.3: Create employee_sales_temp with employee_id,
-- order_count, total_sales and average_order. Aggregate orders_temp
-- by employee_id and include only employees with at least 5 orders.

-- Task 1.4: Use UPDATE ... FROM to update employees_temp using
-- employee_sales_temp, matching employees_temp.id to employee_id.
-- Increase salary by 8% when total_sales is above the average
-- total_sales in employee_sales_temp; otherwise increase by 3%.
-- Update only matching employees with positive total_sales.

-- Task 1.5: Create department_salary_temp with department_id,
-- employee_count, average_salary and max_salary from employees_temp.

-- Task 1.6: Use UPDATE ... FROM with department_salary_temp.
-- For departments with at least 3 employees, increase salary by 2%
-- for employees earning below the department average.

-- Task 1.7: Delete test employees with IDs 99001, 99002 and 99003
-- whose salary is still below 5000.

-- Task 1.8: Produce a department report with employee_count,
-- average_salary, minimum_salary and maximum_salary.
-- Sort by average_salary descending.


-- ============================================================
-- CASE 2. ORDER DATA QUALITY AND ENRICHMENT
-- Schema: company
-- ============================================================

-- Task 2.1: Create high_value_orders_temp with the same structure
-- as orders_temp but without records.

-- Task 2.2: Insert into high_value_orders_temp all orders from
-- orders_temp whose amount is greater than the overall average.
-- Use INSERT INTO ... SELECT.

-- Task 2.3: Create employee_order_metrics_temp with employee_id,
-- order_count, total_amount and average_amount. Include employees
-- with at least 3 orders.

-- Task 2.4: Use UPDATE ... FROM to increase amount by 5% in
-- orders_temp for orders belonging to employees whose total_amount
-- is greater than the average total_amount in employee_order_metrics_temp.

-- Task 2.5: Add two test orders:
-- (99001, 99001, 150, TIMESTAMP '2024-02-01 09:00:00')
-- (99002, 99002, 250, TIMESTAMP '2024-02-02 10:00:00')
-- Column order: employee_id, customer_id, amount, created_at.

-- Task 2.6: Create test_orders_temp containing only those two
-- test orders. Identify them using all four column values.

-- Task 2.7: Delete from orders_temp the records matching
-- test_orders_temp. Use DELETE ... USING and match all four columns.

-- Task 2.8: Summarize high_value_orders_temp:
-- order_count, distinct_employee_count, total_amount,
-- average_amount, minimum_amount and maximum_amount.


-- ============================================================
-- CASE 3. FAMILY PAYMENT REVIEW
-- Schema: family
-- ============================================================

-- Task 3.1: Create family_member_payment_metrics_temp with
-- family_member, payment_count, total_quantity, total_value and
-- average_unit_price. Calculate total_value as SUM(amount * unit_price).
-- Include family members with at least 2 payment records.

-- Task 3.2: Use UPDATE ... FROM to increase unit_price by 5%
-- in payments_temp when the matching familymembers_temp record
-- has a non-NULL status. Match family_member to member_id.

-- Task 3.3: Use UPDATE ... FROM with
-- family_member_payment_metrics_temp to increase unit_price by 3%
-- for payments belonging to members whose total_value is above
-- the average total_value in that metrics table.

-- Task 3.4: Insert a test payment:
-- family_member = 99001, date = DATE '2024-03-01',
-- amount = 2, unit_price = 125.

-- Task 3.5: Delete that test payment using all four identifying
-- columns: family_member, date, amount and unit_price.

-- Task 3.6: Create a family-member payment report using LEFT JOIN.
-- Display member_id, member_name, payment_count and total_value.
-- Include members without payments and use COALESCE to show zero.


-- ============================================================
-- CASE 4. PASSENGER DATA CLEANUP AND ENRICHMENT
-- Schema: flights
-- ============================================================

-- Task 4.1: Create passenger_trip_metrics_temp with passenger
-- and trip_count, counting rows in pass_in_trip_temp.

-- Task 4.2: Use UPDATE ... FROM to append ' [frequent]' to the
-- passenger name when trip_count > 1. Match passenger_temp.id
-- to passenger_trip_metrics_temp.passenger. Do not append the
-- marker if the name already contains the suffix.

-- Task 4.3: Create frequent_passengers_temp by joining
-- passenger_temp and passenger_trip_metrics_temp. Include
-- passenger_id, passenger_name and trip_count for passengers
-- with more than 1 trip.

-- Task 4.4: Create passenger_copy_temp with the same columns
-- as passenger_temp but no records.

-- Task 4.5: Insert into passenger_copy_temp passengers who are
-- present in frequent_passengers_temp and whose name contains
-- the letter 'a' (case-insensitive). Use JOIN and INSERT ... SELECT.

-- Task 4.6: Insert passenger (99001, 'Temporary Passenger'),
-- then update the name to 'Temporary Passenger - Reviewed'.

-- Task 4.7: Delete the test passenger with id = 99001.

-- Task 4.8: Display frequent_passengers_temp ordered by
-- trip_count descending, then passenger_id. Display
-- passenger_copy_temp ordered by id.


-- ============================================================
-- CASE 5. FLIGHT ACTIVITY CLEANUP
-- Schema: flights
-- ============================================================

-- Task 5.1: Create frequent_passenger_ids_temp with passenger
-- and trip_count for passengers having more than 1 record
-- in pass_in_trip_temp.

-- Task 5.2: Create pass_in_trip_review_temp as a full TEMP copy
-- of pass_in_trip_temp.

-- Task 5.3: Use DELETE ... USING to remove from
-- pass_in_trip_review_temp all rows belonging to passengers
-- listed in frequent_passenger_ids_temp.

-- Task 5.4: Return original and filtered row counts in one result
-- using two scalar COUNT(*) subqueries.

-- END OF TASKS