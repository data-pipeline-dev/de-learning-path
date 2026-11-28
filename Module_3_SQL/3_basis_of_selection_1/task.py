-- ============================================================
-- MODULE 3 | PRACTICAL WORK
-- Theme: Business data analysis using SQL
-- DBMS: PostgreSQL
-- Schema: company
--
-- Complete the three business cases by writing SQL queries.
-- ============================================================


-- ============================================================
-- CASE 1. STAFFING AND COMPENSATION REVIEW
-- ============================================================
--
-- Business context:
-- The company wants to identify departments with a relatively
-- large number of employees and review their salary levels.
--
-- Task:
-- Analyze employees whose salaries are between 100,000 and
-- 200,000 inclusive.
--
-- Requirements:
-- 1. Group the selected employees by department.
-- 2. Calculate the number of employees in each department.
-- 3. Calculate the average, minimum and maximum salary
--    for each department.
-- 4. Include only departments with at least 4 employees
--    meeting the salary condition.
-- 5. Sort the departments by average salary in descending order.
--
-- Expected columns:
-- department_id, employee_count, average_salary,
-- minimum_salary, maximum_salary.
--

-- Write your SQL query below:


-- ============================================================
-- CASE 2. EMPLOYEE SALES PERFORMANCE
-- ============================================================
--
-- Business context:
-- Management wants to evaluate employees' order activity
-- during the 2023 calendar year.
--
-- Task:
-- Analyze the number and value of orders associated with
-- each employee during 2023.
--
-- Requirements:
-- 1. Consider orders created from 2023-01-01 inclusive
--    up to, but not including, 2024-01-01.
-- 2. Group orders by employee_id.
-- 3. Calculate the number of orders for each employee.
-- 4. Calculate the total and average order amount.
-- 5. Include only employees with more than 1 order
--    and total order amounts greater than 1,000.
-- 6. Sort employees by total sales in descending order.
--
-- Expected columns:
-- employee_id, order_count, total_sales, average_order.
--

-- Write your SQL query below:


-- ============================================================
-- CASE 3. CUSTOMER VALUE SEGMENTATION
-- ============================================================
--
-- Business context:
-- The company wants to identify customers who make repeated
-- purchases and generate substantial total spending.
--
-- Task:
-- Analyze customer orders with an amount between 100 and
-- 1,000 inclusive.
--
-- Requirements:
-- 1. Group qualifying orders by customer_id.
-- 2. Calculate the number of qualifying orders.
-- 3. Calculate each customer's total and average order amount.
-- 4. Determine the largest qualifying order for each customer.
-- 5. Include only customers with at least 2 qualifying orders
--    and total spending greater than 1,000.
-- 6. Sort customers by total spending in descending order.
--    If total spending is equal, sort by customer_id ascending.
--
-- Expected columns:
-- customer_id, order_count, total_spending,
-- average_order, largest_order.
--

-- Write your SQL query below:


-- ============================================================
-- END OF PRACTICAL WORK
-- ============================================================