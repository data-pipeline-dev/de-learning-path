-- ============================================================
-- MODULE 7 | PRACTICAL WORK
-- DATABASE OBJECTS AND SCHEMA DESIGN
-- DBMS: PostgreSQL
-- ============================================================

-- IMPORTANT:
-- All operations must be performed using temporary objects.
-- Do not modify original tables or schemas.


-- ============================================================
-- CASE 1. EMPLOYEE DATA STRUCTURE
-- Topics: CREATE TABLE AS, data types, constraints, indexes
-- ============================================================

-- 1. Create an empty temporary table based on company.employees.
-- Use WHERE 1=2 to copy the column structure without records.

-- 2. Add the following constraints:
--    employee_id  - PRIMARY KEY
--    department_id - NOT NULL
--    salary        - NOT NULL
--    salary        - CHECK (salary >= 0)

-- 3. Insert employee_id, department_id and salary
--    from company.employees.
--    Exclude records where department_id or salary is NULL.

-- 4. Create an index on department_id.

-- 5. Create a temporary view named tmp_department_salary.
-- It should contain:
--    department_id
--    employee_count
--    average_salary
--    minimum_salary
--    maximum_salary

-- 6. Retrieve departments with at least two employees.
-- Sort by average_salary in descending order.


-- ============================================================
-- CASE 2. FAMILY PAYMENT DATA MANAGEMENT
-- Topics: data types, constraints, DELETE, TRUNCATE
-- ============================================================

-- 1. Create a temporary table based on family.payments.
-- Include:
--    family_member
--    payment_date
--    amount
--    unit_price

-- 2. Create the table without copying any records.
-- Add constraints:
--    family_member - NOT NULL
--    payment_date  - NOT NULL
--    amount        - CHECK (amount >= 0)
--    unit_price    - CHECK (unit_price >= 0)

-- 3. Insert data from family.payments.

-- 4. Create another temporary table based on the first one.
-- This table will be used to practise deleting records.

-- 5. Use DELETE to remove records where amount = 0.
-- Check how many records remain.

-- 6. Use TRUNCATE to remove all remaining records.
-- Check that the table is empty.

-- 7. Explain the difference between DELETE and TRUNCATE
--    based on the operations performed.


-- ============================================================
-- CASE 3. FLIGHT ROUTES AND DATABASE OBJECTS
-- Topics: VIEW, indexes, information_schema
-- ============================================================

-- 1. Create a temporary table based on flights.trip.
-- Include:
--    id
--    town_from
--    town_to
--    time_out
--    time_in

-- 2. Copy the data from flights.trip into the temporary table.

-- 3. Create an index on town_from.

-- 4. Create a temporary view named tmp_flight_routes.
-- It should display:
--    id
--    town_from
--    town_to
--    time_out
--    time_in

-- 5. Use the view to calculate the number of trips
--    for each departure town.

-- 6. Use information_schema to retrieve the structure
--    of tables in the company, family, flights and schedule
--    schemas. Display:
--    table_schema
--    table_name
--    column_name
--    data_type
--    is_nullable

-- 7. Retrieve the list of tables in these four schemas.