-- Module 4 — SQL Practice (PostgreSQL)
-- У DBeaver виконай цей файл один раз для створення схеми practice_sql.
DROP SCHEMA IF EXISTS practice_sql CASCADE;
CREATE SCHEMA practice_sql;
SET search_path TO practice_sql;
CREATE TABLE departments(department_id text PRIMARY KEY, department_name text NOT NULL);
CREATE TABLE employees(employee_id text PRIMARY KEY, employee_name text NOT NULL, department_id text REFERENCES departments(department_id), salary integer NOT NULL, hire_date date NOT NULL);
CREATE TABLE customers(customer_id text PRIMARY KEY, customer_name text NOT NULL, city text NOT NULL, segment text NOT NULL);
CREATE TABLE orders(order_id integer PRIMARY KEY, customer_id text REFERENCES customers(customer_id), employee_id text REFERENCES employees(employee_id), order_date date NOT NULL, amount integer NOT NULL, status text NOT NULL);
INSERT INTO departments VALUES ('D1','Sales'),('D2','Analytics'),('D3','Operations');
INSERT INTO employees VALUES ('E01','Alice','D1',60000,'2022-01-10'),('E02','Bohdan','D1',72000,'2021-06-15'),('E03','Cara','D2',68000,'2023-03-01'),('E04','Danylo','D3',55000,'2020-11-20'),('E05','Eva','D2',80000,'2019-09-12');
INSERT INTO customers VALUES ('C01','Anna','Kyiv','Retail'),('C02','Mark','Lviv','Retail'),('C03','Iryna','Kyiv','Business'),('C04','Oleh','Odesa','Retail'),('C05','Sofia','Lviv','Business'),('C06','Taras','Dnipro','Retail');
INSERT INTO orders VALUES (101,'C01','E01','2026-01-05',120,'paid'),(102,'C02','E02','2026-01-07',250,'paid'),(103,'C01','E03','2026-01-08',80,'pending'),(104,'C03','E01','2026-02-01',500,'paid'),(105,'C04','E04','2026-02-03',320,'failed'),(106,'C02','E02','2026-02-10',150,'paid'),(107,'C05','E05','2026-02-11',700,'paid'),(108,'C03','E03','2026-03-01',90,'pending'),(109,'C01','E01','2026-03-05',400,'paid'),(110,'C04','E04','2026-03-10',220,'paid'),(111,'C05','E05','2026-03-15',110,'failed'),(112,'C02','E02','2026-03-20',600,'paid');

-- Далі виконуй SELECT-запити з умов Practice Lab окремо.
