
-- Check that the temporary copies were created.
SELECT 'company.employees' AS source_table, COUNT(*) AS rows FROM employees_temp
UNION ALL SELECT 'company.orders', COUNT(*) FROM orders_temp
UNION ALL SELECT 'family.familymembers', COUNT(*) FROM familymembers_temp
UNION ALL SELECT 'family.payments', COUNT(*) FROM payments_temp
UNION ALL SELECT 'flights.passenger', COUNT(*) FROM passenger_temp
UNION ALL SELECT 'flights.pass_in_trip', COUNT(*) FROM pass_in_trip_temp
UNION ALL SELECT 'flights.trip', COUNT(*) FROM trip_temp
UNION ALL SELECT 'schedule.schedule', COUNT(*) FROM schedule_temp;

-- CASE 1. EMPLOYEE RECORDS MANAGEMENT | company
-- Topics: INSERT, UPDATE, DELETE, RETURNING
-- 1.1 Add test employee (999999, 1, 5000) and return the inserted row.
-- 1.2 Increase this test employee's salary by 10%; return id and salary.
-- 1.3 Delete only employee_id 999999 and return the deleted row.
-- 1.4 Verify that employee_id 999999 is no longer present.

-- CASE 2. CUSTOMER ORDERS PROCESSING | company
-- Topics: CREATE TEMP TABLE, INSERT INTO SELECT, UPDATE
-- 2.1 Create orders_review_temp with the same columns as orders_temp,
--     but without copying any rows.
-- 2.2 Copy all rows from orders_temp where amount > 1000.
-- 2.3 Increase amount by 5% for all rows in orders_review_temp; return rows.
-- 2.4 Show the number of copied orders and their total amount.

-- CASE 3. FAMILY PAYMENTS MANAGEMENT | family
-- Topics: INSERT, UPDATE, DELETE, RETURNING
-- 3.1 Create payments_work_temp as a copy of payments_temp.
-- 3.2 Increase unit_price by 10% where unit_price > 0; return changed rows.
-- 3.3 Delete rows with amount = 0 from payments_work_temp; return deleted rows.
-- 3.4 Count the remaining rows.

-- CASE 4. PASSENGER DATA MANAGEMENT | flights
-- Topics: PRIMARY KEY, UPSERT, ON CONFLICT
-- 4.1 Create passenger_work_temp as a copy of passenger_temp.
--     Check for duplicate id values. If none, add PRIMARY KEY on id.
-- 4.2 Insert passenger (999999, 'Test Passenger') and return the row.
-- 4.3 UPSERT id 999999 with name 'Updated Test Passenger'; return result.
-- 4.4 Try inserting id 999999 with ON CONFLICT DO NOTHING; verify one row.
-- 4.5 Delete the test passenger and return the deleted row.

-- CASE 5. FLIGHT DATA AND TRANSACTIONS | flights
-- Topics: BEGIN, SAVEPOINT, ROLLBACK TO SAVEPOINT, COMMIT
-- 5.1 Create trip_work_temp as a copy of trip_temp.
-- 5.2 Start a transaction, create a SAVEPOINT, then create an empty
--     temporary test table from trip_work_temp. Roll back to SAVEPOINT
--     and COMMIT.
-- 5.3 Explain in a SQL comment which operation was rolled back.

-- CASE 6. SCHEDULE DATA MANAGEMENT | schedule
-- Topics: INSERT INTO SELECT, DELETE, ctid
-- 6.1 Create schedule_work_temp as a copy of schedule_temp.
-- 6.2 Select one row and display its ctid. ctid is not a business key.
-- 6.3 Duplicate one row using INSERT INTO ... SELECT and ctid.
-- 6.4 Display ctid values, identify the extra copy, and delete only it.
--     Do not guess the ctid value.
-- 6.5 Verify the final row count.

-- CASE 7. DATA QUALITY CHECKS | all four schemas
-- 7.1 Check whether employees_temp contains duplicate employee_id values.
-- 7.2 Check whether passenger_temp contains duplicate id values.
-- 7.3 Explain why duplicate checks are needed before PRIMARY KEY/UNIQUE.

-- END OF TASKS
