
-- ============================================================
-- MODULE 6 | ADVANCED SQL
-- SOLUTIONS
-- DBMS: PostgreSQL
-- SCHEMAS: company, family, schedule, flights
-- ============================================================


-- ============================================================
-- CASE 1. COMPANY WORKFORCE AND PERFORMANCE ANALYTICS
-- ============================================================

-- TASK 1. Employee compensation and employment history

SELECT
    e.id,
    e.name,
    d.name AS department_name,
    CAST(e.salary AS NUMERIC(12,2)) AS salary,
    e.hired_at,
    EXTRACT(YEAR FROM AGE(CURRENT_DATE, e.hired_at))::INTEGER
        AS years_employed
FROM company.employees e
JOIN company.departments d
    ON d.id = e.department_id
ORDER BY d.name, e.name;


-- TASK 2. Salary comparison within departments

SELECT
    e.name,
    d.name AS department_name,
    e.salary,
    ROUND(
        AVG(e.salary) OVER (
            PARTITION BY e.department_id
        ),
        2
    ) AS department_avg_salary,
    ROUND(
        e.salary - AVG(e.salary) OVER (
            PARTITION BY e.department_id
        ),
        2
    ) AS salary_difference
FROM company.employees e
JOIN company.departments d
    ON d.id = e.department_id
ORDER BY d.name, e.salary DESC;


-- TASK 3. Employee salary ranking

SELECT
    e.name,
    d.name AS department_name,
    e.salary,
    DENSE_RANK() OVER (
        PARTITION BY e.department_id
        ORDER BY e.salary DESC
    ) AS salary_rank
FROM company.employees e
JOIN company.departments d
    ON d.id = e.department_id
ORDER BY d.name, salary_rank;


-- TASK 4. Employee order performance

WITH employee_orders AS (
    SELECT
        employee_id,
        COUNT(id) AS orders_count,
        SUM(amount) AS total_amount
    FROM company.orders
    GROUP BY employee_id
)
SELECT
    e.id,
    e.name,
    COALESCE(eo.orders_count, 0) AS orders_count,
    COALESCE(eo.total_amount, 0)::NUMERIC(12,2)
        AS total_amount
FROM company.employees e
LEFT JOIN employee_orders eo
    ON eo.employee_id = e.id
ORDER BY total_amount DESC;


-- TASK 5. Department performance report

WITH employee_stats AS (
    SELECT
        department_id,
        COUNT(*) AS employees_count,
        AVG(salary) AS avg_salary
    FROM company.employees
    GROUP BY department_id
),
order_stats AS (
    SELECT
        e.department_id,
        SUM(o.amount) AS total_amount
    FROM company.employees e
    JOIN company.orders o
        ON o.employee_id = e.id
    GROUP BY e.department_id
)
SELECT
    d.name AS department_name,
    es.employees_count,
    ROUND(es.avg_salary, 2) AS avg_salary,
    COALESCE(os.total_amount, 0)::NUMERIC(12,2)
        AS total_amount,
    DENSE_RANK() OVER (
        ORDER BY COALESCE(os.total_amount, 0) DESC
    ) AS department_rank
FROM company.departments d
LEFT JOIN employee_stats es
    ON es.department_id = d.id
LEFT JOIN order_stats os
    ON os.department_id = d.id
ORDER BY department_rank;


-- ============================================================
-- CASE 2. FAMILY EXPENDITURE AND CONSUMPTION ANALYSIS
-- ============================================================

-- TASK 1. Family member age analysis

SELECT
    member_id,
    member_name,
    status,
    birthday,
    EXTRACT(
        YEAR FROM AGE(CURRENT_DATE, birthday::DATE)
    )::INTEGER AS age
FROM family.family_members
ORDER BY age DESC;


-- TASK 2. Monthly expenditure analysis

SELECT
    fm.member_name,
    DATE_TRUNC('month', p.date::TIMESTAMP) AS expense_month,
    ROUND(
        SUM(p.amount::NUMERIC * p.unit_price::NUMERIC),
        2
    ) AS monthly_expenses
FROM family.payments p
JOIN family.family_members fm
    ON fm.member_id = p.family_member
GROUP BY
    fm.member_id,
    fm.member_name,
    DATE_TRUNC('month', p.date::TIMESTAMP)
ORDER BY fm.member_name, expense_month;


-- TASK 3. Cumulative expenditure

WITH monthly_expenses AS (
    SELECT
        fm.member_id,
        fm.member_name,
        DATE_TRUNC('month', p.date::TIMESTAMP) AS expense_month,
        SUM(p.amount::NUMERIC * p.unit_price::NUMERIC)
            AS monthly_expenses
    FROM family.payments p
    JOIN family.family_members fm
        ON fm.member_id = p.family_member
    GROUP BY
        fm.member_id,
        fm.member_name,
        DATE_TRUNC('month', p.date::TIMESTAMP)
)
SELECT
    member_name,
    expense_month,
    monthly_expenses,
    SUM(monthly_expenses) OVER (
        PARTITION BY member_id
        ORDER BY expense_month
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_expenses
FROM monthly_expenses
ORDER BY member_name, expense_month;


-- TASK 4. Product category purchase ranking

WITH product_expenses AS (
    SELECT
        gt.good_type_name,
        g.good_name,
        SUM(p.amount::NUMERIC * p.unit_price::NUMERIC)
            AS total_expenses
    FROM family.payments p
    JOIN family.goods g
        ON g.good_id = p.good
    JOIN family.good_types gt
        ON gt.good_type_id = g.type
    GROUP BY
        gt.good_type_name,
        g.good_name
)
SELECT
    good_type_name,
    good_name,
    total_expenses,
    DENSE_RANK() OVER (
        PARTITION BY good_type_name
        ORDER BY total_expenses DESC
    ) AS purchase_rank
FROM product_expenses
ORDER BY good_type_name, purchase_rank;


-- TASK 5. Household expenditure distribution

WITH member_expenses AS (
    SELECT
        fm.member_id,
        fm.member_name,
        SUM(p.amount::NUMERIC * p.unit_price::NUMERIC)
            AS total_expenses
    FROM family.family_members fm
    JOIN family.payments p
        ON p.family_member = fm.member_id
    GROUP BY fm.member_id, fm.member_name
)
SELECT
    member_name,
    ROUND(total_expenses, 2) AS total_expenses,
    ROUND(
        100.0 * total_expenses /
        NULLIF(SUM(total_expenses) OVER (), 0),
        2
    ) AS household_share_percent
FROM member_expenses
ORDER BY total_expenses DESC;


-- ============================================================
-- CASE 3. SCHOOL SCHEDULE AND TEACHER PERFORMANCE
-- ============================================================

-- TASK 1. Schedule and lesson duration

SELECT
    sc.id AS schedule_id,
    sc.date,
    cl.name AS class_name,
    sj.name AS subject_name,
    CONCAT(
        tc.last_name, ' ',
        tc.first_name, ' ',
        tc.middle_name
    ) AS teacher_name,
    sc.classroom,
    tp.start_pair,
    tp.end_pair,
    tp.end_pair - tp.start_pair AS lesson_duration
FROM schedule.schedule sc
JOIN schedule.class cl
    ON cl.id = sc.class
JOIN schedule.subject sj
    ON sj.id = sc.subject
JOIN schedule.teacher tc
    ON tc.id = sc.teacher
JOIN schedule.timepair tp
    ON tp.id = sc.number_pair
ORDER BY sc.date, cl.name, sc.number_pair;


-- TASK 2. Chronological lesson numbering

SELECT
    sc.class,
    cl.name AS class_name,
    sc.date,
    sc.number_pair,
    sj.name AS subject_name,
    ROW_NUMBER() OVER (
        PARTITION BY sc.class
        ORDER BY sc.date, sc.number_pair
    ) AS lesson_sequence
FROM schedule.schedule sc
JOIN schedule.class cl
    ON cl.id = sc.class
JOIN schedule.subject sj
    ON sj.id = sc.subject
ORDER BY class_name, lesson_sequence;


-- TASK 3. Teacher workload analysis

SELECT
    tc.id AS teacher_id,
    tc.last_name,
    tc.first_name,
    COUNT(sc.id) AS lessons_count,
    SUM(tp.end_pair - tp.start_pair) AS total_teaching_time
FROM schedule.teacher tc
JOIN schedule.schedule sc
    ON sc.teacher = tc.id
JOIN schedule.timepair tp
    ON tp.id = sc.number_pair
GROUP BY
    tc.id,
    tc.last_name,
    tc.first_name
ORDER BY lessons_count DESC;


-- TASK 4. Teacher ranking by subject

WITH teacher_workload AS (
    SELECT
        sc.subject,
        sc.teacher,
        sj.name AS subject_name,
        tc.last_name,
        tc.first_name,
        COUNT(sc.id) AS lessons_count
    FROM schedule.schedule sc
    JOIN schedule.subject sj
        ON sj.id = sc.subject
    JOIN schedule.teacher tc
        ON tc.id = sc.teacher
    GROUP BY
        sc.subject,
        sc.teacher,
        sj.name,
        tc.last_name,
        tc.first_name
)
SELECT
    subject_name,
    last_name,
    first_name,
    lessons_count,
    DENSE_RANK() OVER (
        PARTITION BY subject
        ORDER BY lessons_count DESC
    ) AS teacher_rank
FROM teacher_workload
ORDER BY subject_name, teacher_rank;


-- TASK 5. Intervals between lessons

WITH lesson_dates AS (
    SELECT DISTINCT
        class,
        date
    FROM schedule.schedule
)
SELECT
    cl.name AS class_name,
    ld.date AS lesson_date,
    LAG(ld.date) OVER (
        PARTITION BY ld.class
        ORDER BY ld.date
    ) AS previous_lesson_date,
    ld.date - LAG(ld.date) OVER (
        PARTITION BY ld.class
        ORDER BY ld.date
    ) AS days_since_previous_lesson
FROM lesson_dates ld
JOIN schedule.class cl
    ON cl.id = ld.class
ORDER BY class_name, lesson_date;


-- ============================================================
-- CASE 4. AIRLINE OPERATIONS AND PASSENGER ANALYTICS
-- ============================================================

-- TASK 1. Flight duration analysis

SELECT
    t.id AS flight_id,
    c.name AS airline_name,
    t.plane,
    t.town_from,
    t.town_to,
    t.time_out,
    t.time_in,
    t.time_in - t.time_out AS flight_duration
FROM flights.trip t
JOIN flights.company c
    ON c.id = t.company
ORDER BY t.time_out;


-- TASK 2. Time between airline departures

SELECT
    c.name AS airline_name,
    t.id AS flight_id,
    t.time_out,
    LAG(t.time_out) OVER (
        PARTITION BY t.company
        ORDER BY t.time_out
    ) AS previous_departure,
    t.time_out - LAG(t.time_out) OVER (
        PARTITION BY t.company
        ORDER BY t.time_out
    ) AS departure_interval
FROM flights.trip t
JOIN flights.company c
    ON c.id = t.company
ORDER BY airline_name, t.time_out;


-- TASK 3. Passenger load per flight

SELECT
    t.id AS flight_id,
    c.name AS airline_name,
    t.town_from,
    t.town_to,
    COUNT(pit.passenger) AS passengers_count
FROM flights.trip t
JOIN flights.company c
    ON c.id = t.company
LEFT JOIN flights.pass_in_trip pit
    ON pit.trip = t.id
GROUP BY
    t.id,
    c.name,
    t.town_from,
    t.town_to
ORDER BY passengers_count DESC;


-- TASK 4. Passenger activity ranking

WITH passenger_stats AS (
    SELECT
        p.id,
        p.name,
        COUNT(pit.trip) AS flights_count
    FROM flights.passenger p
    JOIN flights.pass_in_trip pit
        ON pit.passenger = p.id
    GROUP BY p.id, p.name
)
SELECT
    id,
    name,
    flights_count,
    DENSE_RANK() OVER (
        ORDER BY flights_count DESC
    ) AS passenger_rank
FROM passenger_stats
ORDER BY passenger_rank, name;


-- TASK 5. Cumulative airline activity

SELECT
    c.name AS airline_name,
    t.id AS flight_id,
    t.time_out,
    COUNT(*) OVER (
        PARTITION BY t.company
        ORDER BY t.time_out, t.id
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_flights
FROM flights.trip t
JOIN flights.company c
    ON c.id = t.company
ORDER BY airline_name, t.time_out, t.id;