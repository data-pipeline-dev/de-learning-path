-- ============================================================
-- MODULE 3 | PRACTICAL WORK
-- SOLUTIONS
-- DBMS: PostgreSQL
-- Schema: company
-- ============================================================


-- ============================================================
-- CASE 1. STAFFING AND COMPENSATION REVIEW
-- ============================================================
--
-- Identify departments with at least 2 employees whose
-- recorded salaries are between 2,000 and 8,000 inclusive.
-- Calculate employee count and salary statistics.
--

SELECT
    department_id,
    COUNT(*) AS employee_count,
    ROUND(AVG(salary), 2) AS average_salary,
    MIN(salary) AS minimum_salary,
    MAX(salary) AS maximum_salary
FROM company.employees
WHERE salary BETWEEN 100000 AND 200000
GROUP BY department_id
HAVING COUNT(*) >= 4
ORDER BY average_salary DESC;


-- ============================================================
-- CASE 2. EMPLOYEE SALES PERFORMANCE
-- ============================================================
--
-- Compare employee sales performance during calendar year 2025.
-- Include only valid orders assigned to an employee.
--

SELECT
    employee_id,
    COUNT(*) AS order_count,
    SUM(amount) AS total_sales,
    ROUND(AVG(amount), 2) AS average_order
FROM company.orders
WHERE created_at >= TIMESTAMP '2023-01-01 00:00:00'
  AND created_at <  TIMESTAMP '2024-01-01 00:00:00'
GROUP BY employee_id
HAVING COUNT(*) > 1
   AND SUM(amount) > 1000
ORDER BY total_sales DESC;


-- ============================================================
-- CASE 3. CUSTOMER VALUE SEGMENTATION
-- ============================================================
--
-- Identify customers with at least 2 qualifying orders
-- and total spending greater than 1,000.
--

SELECT
    customer_id,
    COUNT(*) AS order_count,
    SUM(amount) AS total_spending,
    ROUND(AVG(amount), 2) AS average_order,
    MAX(amount) AS largest_order
FROM company.orders
WHERE amount BETWEEN 100 AND 1000
GROUP BY customer_id
HAVING COUNT(*) >= 2
   AND SUM(amount) > 1000
ORDER BY total_spending DESC, customer_id ASC;


-- ============================================================
-- END OF SOLUTIONS
-- ============================================================