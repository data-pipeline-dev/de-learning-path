# Module 5 — Pandas Practice
# Install: python -m pip install pandas==2.2.3
# Run: python practice.py
import pandas as pd
orders = pd.DataFrame({'order_id':[101,102,103,104,105,106,107,108],'customer_id':['C1','C2','C1','C3','C2','C4','C3','C1'],'amount':[120,250,80,500,150,700,None,-20],'status':['paid','paid','pending','paid','paid','paid','failed','paid'],'order_date':['2026-01-05','2026-01-07','2026-01-08','2026-02-01','2026-02-10','2026-02-11','2026-03-01','2026-03-05']})
customers = pd.DataFrame({'customer_id':['C1','C2','C3','C4'],'customer_name':['Anna','Mark','Iryna','Oleh']})

# 1. Дослідження DataFrame
# Створи змінну result, що містить кортеж із кількості рядків і стовпців orders.
result = None

# 2. Вибір оплачених замовлень
# Створи result із рядків, де status дорівнює paid. Залиш усі колонки.
result = None

# 3. Виручка лише валідних оплат
# Обчисли суму amount для paid-замовлень із додатною сумою. Пропуски та від'ємні суми не враховуй. Запиши число в result.
result = None

# 4. Підрахунок пропусків
# Створи result — Series із кількістю пропущених значень у кожній колонці.
result = None

# 5. Відокремлення відхилених рядків
# Створи result із рядків, де amount відсутній або не є додатним. Не змінюй orders.
result = None

# 6. Додавання суми з ПДВ
# Створи копію orders у result і додай колонку amount_with_tax, що дорівнює amount * 1.2. Не змінюй початковий DataFrame.
result = None

# 7. Агрегація за статусом
# Побудуй DataFrame result із сумою amount для кожного status. Пропуски в amount ігноруються. Відсортуй за status.
result = None

# 8. З'єднання з довідником клієнтів
# Об'єднай orders із customers за customer_id через left join. Результат має містити customer_name і зберегти всі 8 рядків.
result = None

# 9. Перевірка унікальності довідника
# Створи result як True, якщо customer_id у customers унікальний, інакше False.
result = None

# 10. Місячна виручка
# Візьми лише paid-замовлення з amount > 0. Створи колонку month у форматі YYYY-MM та порахуй суму за місяцем. result має містити month і revenue.
result = None

# 11. Нормалізація статусів
# Створи result — копію orders, де status очищено від зайвих пробілів і приведено до нижнього регістру.
result = None

# 12. Топ клієнт за валідною виручкою
# З'єднай orders із customers, залиш paid-замовлення з amount > 0, порахуй виручку за клієнтом і поверни один рядок із найбільшою виручкою: customer_name та revenue.
result = None

# 13. Звіт якості
# Створи словник result із ключами total_rows, missing_amount, non_positive_amount, duplicate_order_id.
result = None

# 14. Валідація схеми
# Поверни список колонок, яких бракує у required = ['order_id','customer_id','amount','status','order_date']. Порівнюй із orders.columns і зберігай порядок required.
required = ['order_id','customer_id','amount','status','order_date']
result = None

# 15. Контроль після merge
# Об'єднай orders та customers. Поверни True, якщо кількість рядків після merge дорівнює кількості до merge та order_id залишився унікальним.
merged = orders.merge(customers, on='customer_id', how='left')
result = None


# --- Перевірки ---
# Виконуй по одному завданню: реалізуй блок, додай print(result), розкоментуй його assert.

# Task 1: Дослідження DataFrame
# assert result == (8, 5)

# Task 2: Вибір оплачених замовлень
# assert result['order_id'].tolist() == [101,102,104,105,106,108]

# Task 3: Виручка лише валідних оплат
# assert result == 1720

# Task 4: Підрахунок пропусків
# assert result['amount'] == 1
# assert result.sum() == 1

# Task 5: Відокремлення відхилених рядків
# assert result['order_id'].tolist() == [107,108]

# Task 6: Додавання суми з ПДВ
# assert round(result.loc[result.order_id == 101, 'amount_with_tax'].iloc[0],2) == 144
# assert 'amount_with_tax' not in orders.columns

# Task 7: Агрегація за статусом
# actual = dict(zip(result['status'], result['amount']))
# assert actual == {'failed':0.0,'paid':1700.0,'pending':80.0}

# Task 8: З'єднання з довідником клієнтів
# assert len(result) == 8
# assert result.loc[result.order_id == 101, 'customer_name'].iloc[0] == 'Anna'
# assert result['customer_name'].isna().sum() == 0

# Task 9: Перевірка унікальності довідника
# assert result is True

# Task 10: Місячна виручка
# actual = dict(zip(result['month'], result['revenue']))
# assert actual == {'2026-01':370,'2026-02':1350}

# Task 11: Нормалізація статусів
# assert result['status'].tolist() == ['paid','paid','pending','paid','paid','paid','failed','paid']
# assert orders['status'].iloc[0] == 'paid'

# Task 12: Топ клієнт за валідною виручкою
# assert result.iloc[0]['customer_name'] == 'Oleh'
# assert result.iloc[0]['revenue'] == 700

# Task 13: Звіт якості
# assert result == {'total_rows':8,'missing_amount':1,'non_positive_amount':1,'duplicate_order_id':0}

# Task 14: Валідація схеми
# assert result == []

# Task 15: Контроль після merge
# assert result is True
