"""Module 5 — Pandas Practice.

Реалізуй функції task_01 ... task_15. Кожна функція повертає результат
відповідного завдання та не повинна змінювати вхідні DataFrame.
"""
import pandas as pd

orders = pd.DataFrame({
    "order_id": [101, 102, 103, 104, 105, 106, 107, 108],
    "customer_id": ["C1", "C2", "C1", "C3", "C2", "C4", "C3", "C1"],
    "amount": [120, 250, 80, 500, 150, 700, None, -20],
    "status": ["paid", "paid", "pending", "paid", "paid", "paid", "failed", "paid"],
    "order_date": ["2026-01-05", "2026-01-07", "2026-01-08", "2026-02-01",
                   "2026-02-10", "2026-02-11", "2026-03-01", "2026-03-05"],
})
customers = pd.DataFrame({
    "customer_id": ["C1", "C2", "C3", "C4"],
    "customer_name": ["Anna", "Mark", "Iryna", "Oleh"],
})


# 1. Поверни кортеж (кількість рядків, кількість стовпців) для orders.
def task_01(orders, customers):
    raise NotImplementedError


# 2. Поверни всі оплачені замовлення зі збереженням усіх колонок.
def task_02(orders, customers):
    raise NotImplementedError


# 3. Сума amount для paid-замовлень із додатною сумою.
def task_03(orders, customers):
    raise NotImplementedError


# 4. Поверни Series із кількістю пропусків у кожній колонці.
def task_04(orders, customers):
    raise NotImplementedError


# 5. Поверни рядки, де amount відсутній або не є додатним.
def task_05(orders, customers):
    raise NotImplementedError


# 6. Поверни копію orders з amount_with_tax = amount * 1.2.
def task_06(orders, customers):
    raise NotImplementedError


# 7. Поверни DataFrame status, amount із сумою за статусом, відсортований за status.
def task_07(orders, customers):
    raise NotImplementedError


# 8. Left join orders і customers за customer_id.
def task_08(orders, customers):
    raise NotImplementedError


# 9. Поверни bool: чи унікальний customer_id у customers.
def task_09(orders, customers):
    raise NotImplementedError


# 10. Поверни DataFrame month, revenue для paid-замовлень з amount > 0.
def task_10(orders, customers):
    raise NotImplementedError


# 11. Поверни копію orders зі status без крайніх пробілів і в нижньому регістрі.
def task_11(orders, customers):
    raise NotImplementedError


# 12. Поверни один рядок customer_name, revenue для клієнта з найбільшою
# валідною paid-виручкою.
def task_12(orders, customers):
    raise NotImplementedError


# 13. Поверни словник total_rows, missing_amount, non_positive_amount,
# duplicate_order_id.
def task_13(orders, customers):
    raise NotImplementedError


# 14. Поверни відсутні колонки з required у початковому порядку.
def task_14(orders, customers):
    required = ["order_id", "customer_id", "amount", "status", "order_date"]
    raise NotImplementedError


# 15. Поверни True, якщо left join зберігає кількість рядків і order_id унікальний.
def task_15(orders, customers):
    raise NotImplementedError
