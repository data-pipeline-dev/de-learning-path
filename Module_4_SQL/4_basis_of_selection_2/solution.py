-- CASE 2. FAMILY MEMBERS' PAYMENT ANALYSIS
-- Schema: family
-- Topics: JOIN, CTE, GROUP BY, CASE
-- ============================================================

WITH member_spending AS (
    SELECT
        fm.member_id,
        fm.member_name,
        fm.status,
        COUNT(*) AS payment_count,
        SUM(p.amount * p.unit_price) AS total_spending,
        AVG(p.amount * p.unit_price) AS average_payment
    FROM family.family_members AS fm
    JOIN family.payments AS p
        ON fm.member_id = p.family_member
    GROUP BY
        fm.member_id,
        fm.member_name,
        fm.status
)
SELECT
    member_id,
    member_name,
    status,
    payment_count,
    ROUND(total_spending, 2) AS total_spending,
    ROUND(average_payment, 2) AS average_payment,
    CASE
        WHEN total_spending >= 10000 THEN 'High'
        WHEN total_spending >= 5000 THEN 'Medium'
        ELSE 'Low'
    END AS spending_category
FROM member_spending
ORDER BY total_spending DESC;


-- ============================================================
-- CASE 3. DEPARTMENT COMPENSATION ANALYSIS
-- Schema: company
-- Topics: CTE, GROUP BY, HAVING, CASE
-- ============================================================

WITH department_salary AS (
    SELECT
        department_id,
        COUNT(*) AS employee_count,
        AVG(salary) AS average_salary,
        MIN(salary) AS minimum_salary,
        MAX(salary) AS maximum_salary
    FROM company.employees
    GROUP BY department_id
    HAVING COUNT(*) >= 2
)
SELECT
    department_id,
    employee_count,
    ROUND(average_salary, 2) AS average_salary,
    minimum_salary,
    maximum_salary,
    CASE
        WHEN average_salary >= 150000 THEN 'High'
        WHEN average_salary >= 100000 THEN 'Medium'
        ELSE 'Low'
    END AS salary_category
FROM department_salary
ORDER BY average_salary DESC, department_id;


-- ============================================================
-- CASE 4. FLIGHT ROUTE CONSOLIDATION
-- Schema: flights
-- Topics: UNION, UNION ALL, ORDER BY
-- ============================================================

-- Part A: UNION returns each city once.

SELECT town_from AS city
FROM flights.trip

UNION

SELECT town_to AS city
FROM flights.trip

ORDER BY city;


-- Part B: UNION ALL keeps every route endpoint occurrence.

SELECT
    town_from AS city,
    'Departure' AS route_type
FROM flights.trip

UNION ALL

SELECT
    town_to AS city,
    'Arrival' AS route_type
FROM flights.trip

ORDER BY city, route_type;


-- ============================================================
-- END OF MODULE 4 SOLUTIONS
-- ============================================================