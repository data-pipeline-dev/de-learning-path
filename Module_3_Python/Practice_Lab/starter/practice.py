# Module 3 — Python Practice
# Запуск: python practice.py

# 1. Сума двох чисел
# Напиши функцію add_numbers(a, b), яка повертає суму двох чисел. Функція має працювати з цілими та дробовими числами.
def add_numbers(a, b):
    # поверни суму a та b
    pass

# 2. Нормалізація імені
# Функція normalize_name(name) має прибрати пробіли на краях і привести кожне слово до формату з великої літери: '  aNNa   ivANOVA ' → 'Anna Ivanova'.
def normalize_name(name):
    pass

# 3. Розрахунок суми замовлення
# Функція order_total(price, quantity, discount_pct) повертає суму після знижки у відсотках. Якщо discount_pct дорівнює 0 — знижки немає.
def order_total(price, quantity, discount_pct):
    pass

# 4. Класифікація замовлення
# Функція classify_amount(amount) повертає 'small' для суми до 500 включно, 'medium' для суми від 500 до 1500 включно, і 'large' для більшої суми.
def classify_amount(amount):
    pass

# 5. Підрахунок валідних записів
# У списку amounts є суми замовлень. Функція count_valid_amounts(amounts) повертає кількість додатних значень. Нуль і від'ємні значення не враховуй.
def count_valid_amounts(amounts):
    count = 0
    # доповни цикл
    return count

# 6. Сума додатних значень
# Поверни суму лише додатних значень зі списку. Якщо таких немає, поверни 0.
def sum_positive(values):
    total = 0
    pass

# 7. Пошук найбільшого замовлення
# Функція max_order_amount(amounts) повертає найбільшу суму. Якщо список порожній — повертає None. Не використовуй max().
def max_order_amount(amounts):
    pass

# 8. Унікальні клієнти
# Функція unique_customers(orders) отримує список словників із ключем customer_id. Поверни кількість різних клієнтів.
def unique_customers(orders):
    pass

# 9. Лічильник статусів
# Поверни словник із кількістю кожного статусу в списку замовлень. Наприклад paid: 2, pending: 1.
def count_statuses(orders):
    counts = {}
    pass
    return counts

# 10. Фільтр оплачених замовлень
# Поверни новий список замовлень, у яких status дорівнює 'paid'. Початковий список не змінюй.
def paid_orders(orders):
    pass

# 11. Середній чек
# Обчисли середнє значення amount. Для порожнього списку поверни 0.
def average_amount(orders):
    pass

# 12. Безпечне ділення
# Функція safe_divide(a, b) повертає результат ділення або None, якщо b дорівнює нулю.
def safe_divide(a, b):
    pass

# 13. Перетворення дати
# Функція format_date(value) приймає дату у форматі YYYY-MM-DD та повертає DD.MM.YYYY. Некоректна дата має повертати None.
from datetime import datetime

def format_date(value):
    pass

# 14. Валідація замовлення
# Запис валідний, якщо order_id є додатним int, customer_id — непорожній рядок, amount — додатне число. Поверни True або False.
def is_valid_order(order):
    pass

# 15. Групування продажів за клієнтом
# Поверни словник customer_id → загальна сума amount.
def sales_by_customer(orders):
    totals = {}
    pass
    return totals

# 16. Видалення дублікатів за ID
# Поверни записи без повторів order_id, зберігаючи перший запис і початковий порядок.
def deduplicate_orders(orders):
    pass

# 17. Об'єднання замовлень із клієнтами
# Додай до кожного замовлення customer_name з довідника customers. Якщо клієнта немає — customer_name має бути None. Не змінюй вхідні словники.
def enrich_orders(orders, customers):
    pass

# 18. Розбиття списку на пакети
# Функція chunk_list(items, size) ділить список на підсписки заданого розміру. Останній пакет може бути коротшим. size завжди більше нуля.
def chunk_list(items, size):
    pass

# 19. Топ клієнт за виручкою
# Поверни customer_id клієнта з найбільшою сумою замовлень. Якщо список порожній — None. За однакової суми обери лексикографічно менший ID.
def top_customer(orders):
    pass

# 20. Середнє ковзне значення
# Функція moving_average(values, window) повертає середні значення для кожного повного вікна. Якщо довжина values менша за window — повертає порожній список.
def moving_average(values, window):
    pass

# 21. Останній статус кожного замовлення
# На вході події зі значеннями order_id, changed_at, status. Поверни по одній події на замовлення — з найпізнішим changed_at. Дати у форматі YYYY-MM-DD HH:MM:SS.
def latest_order_status(events):
    pass

# 22. Перевірка схеми CSV
# Функція validate_columns(columns, required) повертає список відсутніх обов'язкових колонок у порядку required. Повторні назви у columns не мають впливати на результат.
def validate_columns(columns, required):
    pass

# 23. Побудова звіту якості
# Порахуй total_rows, missing_customer_id, invalid_amount (amount не число або <= 0), duplicate_order_id. Дублікати рахуй як кількість повторних входжень після першого.
def quality_report(rows):
    pass

# 24. Місячна агрегація
# Вхідні замовлення мають order_date у форматі YYYY-MM-DD і amount. Поверни словник YYYY-MM → сума продажів. Сортування ключів не обов'язкове.
def monthly_sales(orders):
    pass

# 25. Перший неповторюваний символ
# Поверни перший символ рядка, який зустрічається лише один раз. Порівняння чутливе до регістру. Якщо такого символу немає — None.
def first_unique_char(text):
    pass

# 26. Two Sum — індекси
# Поверни індекси двох різних елементів, сума яких дорівнює target. Гарантовано існує рівно одна пара.
def two_sum_indices(nums, target):
    pass

# 27. Обертання списку вправо
# Поверни новий список, обернутий вправо на k позицій. k може бути більшим за довжину списку.
def rotate_right(values, k):
    pass

# 28. Однорівневе розплющення
# Отримай один список із вкладеного списку, розгортаючи лише один рівень вкладеності.
def flatten_once(nested):
    pass

# 29. Топ-N клієнтів
# Поверни список customer_id для n клієнтів із найбільшою сумою amount. За однакової суми ID сортуй за зростанням.
def top_n_customers(orders, n):
    pass

# 30. Злиття двох відсортованих списків
# Об'єднай два відсортовані за зростанням списки в один відсортований список. Не використовуй sorted().
def merge_sorted_lists(a, b):
    pass

# 31. Перевірка паліндрому
# Поверни True, якщо рядок є паліндромом після приведення до нижнього регістру та видалення пробілів.
def is_palindrome(value):
    pass

# 32. Підрахунок слів
# Поверни словник із кількістю кожного слова після приведення до нижнього регістру. Для цієї задачі роздільником є пробіли.
def count_words(text):
    pass

# 33. Безпечне перетворення суми
# Перетвори текстову суму на Decimal. Пробіли по краях дозволені. Якщо формат некоректний — поверни None.
from decimal import Decimal, InvalidOperation

def parse_amount(raw):
    pass

# 34. Пошук пропущених ID
# Для заданого діапазону start..end включно поверни відсутні цілі числа зі списку ids у зростаючому порядку.
def missing_ids(ids, start, end):
    pass

# 35. Префіксні суми
# Поверни список накопичувальних сум: кожна позиція дорівнює сумі всіх попередніх значень включно з поточним.
def running_total(values):
    pass

# 36. Групування ID за статусом
# Поверни словник status → список order_id у порядку появи у вхідному списку.
def group_ids_by_status(orders):
    pass

# 37. Звіт про баланс
# Події мають тип credit або debit і суму amount. Поверни кінцевий баланс, де credit додає, debit віднімає. Початковий баланс задано окремо.
def calculate_balance(events, opening_balance):
    pass

# 38. Відокремлення валідних рядків
# Поверни кортеж (accepted, rejected). Рядок приймається, якщо order_id є додатним int, а amount — додатним int або float.
def split_valid_orders(rows):
    pass

# 39. Найчастіше значення
# Поверни найчастіше значення у списку. Якщо частоти однакові — поверни найменше числове значення. Список не порожній.
def most_frequent(values):
    pass

# 40. Пакетування записів
# Розбий список записів на пакети максимум по batch_size елементів, зберігаючи порядок.
def make_batches(rows, batch_size):
    pass

# 41. Звірка кількості
# Поверни True, якщо input_count дорівнює accepted_count + rejected_count, інакше False.
def reconcile_counts(input_count, accepted_count, rejected_count):
    pass

# 42. Безпечне перетворення на int
# Перетвори значення на int після strip(). Якщо перетворення неможливе — поверни None.
def safe_int(value):
    pass

# 43. Витягування домену email
# Поверни домен після символу @ у нижньому регістрі. Якщо немає рівно одного @ або домен порожній — None.
def extract_email_domain(email):
    pass

# 44. Медіана валідних сум
# Поверни медіану додатних amount. Пропуски та непозитивні значення ігноруй. Якщо валідних сум немає — None.
from statistics import median

def median_valid_amount(orders):
    pass


# --- Перевірки ---
# Розкоментуй assert лише для тієї функції, яку вже реалізував.

# Task 1: Сума двох чисел
# assert add_numbers(2, 3) == 5
# assert add_numbers(-4, 9) == 5
# assert add_numbers(1.5, 2.25) == 3.75

# Task 2: Нормалізація імені
# assert normalize_name('  aNNa   ivANOVA ') == 'Anna Ivanova'
# assert normalize_name('oleh') == 'Oleh'
# assert normalize_name('') == ''

# Task 3: Розрахунок суми замовлення
# assert order_total(100, 2, 10) == 180
# assert order_total(49.5, 2, 0) == 99
# assert order_total(200, 1, 25) == 150

# Task 4: Класифікація замовлення
# assert classify_amount(100) == 'small'
# assert classify_amount(500) == 'small'
# assert classify_amount(501) == 'medium'
# assert classify_amount(1500) == 'medium'
# assert classify_amount(1500.01) == 'large'

# Task 5: Підрахунок валідних записів
# assert count_valid_amounts([100, -5, 0, 250, 10]) == 3
# assert count_valid_amounts([]) == 0
# assert count_valid_amounts([-1, -2]) == 0

# Task 6: Сума додатних значень
# assert sum_positive([10, -3, 5, 0]) == 15
# assert sum_positive([]) == 0
# assert sum_positive([-4, -8]) == 0

# Task 7: Пошук найбільшого замовлення
# assert max_order_amount([12, 90, 45]) == 90
# assert max_order_amount([-5, -2, -9]) == -2
# assert max_order_amount([]) is None

# Task 8: Унікальні клієнти
# data = [{'customer_id':'C1'}, {'customer_id':'C2'}, {'customer_id':'C1'}, {'customer_id':'C3'}]
# assert unique_customers(data) == 3
# assert unique_customers([]) == 0

# Task 9: Лічильник статусів
# data = [{'status':'paid'}, {'status':'pending'}, {'status':'paid'}, {'status':'failed'}]
# assert count_statuses(data) == {'paid':2, 'pending':1, 'failed':1}
# assert count_statuses([]) == {}

# Task 10: Фільтр оплачених замовлень
# data = [{'id':1,'status':'paid'}, {'id':2,'status':'pending'}, {'id':3,'status':'paid'}]
# assert paid_orders(data) == [data[0], data[2]]
# assert len(data) == 3

# Task 11: Середній чек
# assert average_amount([{'amount':100},{'amount':200},{'amount':300}]) == 200
# assert average_amount([]) == 0
# assert average_amount([{'amount':75}]) == 75

# Task 12: Безпечне ділення
# assert safe_divide(10, 2) == 5
# assert safe_divide(7, 2) == 3.5
# assert safe_divide(5, 0) is None

# Task 13: Перетворення дати
# assert format_date('2026-12-05') == '05.12.2026'
# assert format_date('2024-02-29') == '29.02.2024'
# assert format_date('2025-02-29') is None

# Task 14: Валідація замовлення
# assert is_valid_order({'order_id':1,'customer_id':'C1','amount':10}) is True
# assert is_valid_order({'order_id':0,'customer_id':'C1','amount':10}) is False
# assert is_valid_order({'order_id':2,'customer_id':' ','amount':10}) is False
# assert is_valid_order({'order_id':3,'customer_id':'C2','amount':-1}) is False

# Task 15: Групування продажів за клієнтом
# data = [{'customer_id':'C1','amount':100},{'customer_id':'C2','amount':50},{'customer_id':'C1','amount':25}]
# assert sales_by_customer(data) == {'C1':125,'C2':50}

# Task 16: Видалення дублікатів за ID
# data = [{'order_id':1,'v':'a'},{'order_id':2,'v':'b'},{'order_id':1,'v':'c'},{'order_id':3,'v':'d'}]
# assert deduplicate_orders(data) == [data[0],data[1],data[3]]
# assert len(data) == 4

# Task 17: Об'єднання замовлень із клієнтами
# orders=[{'order_id':1,'customer_id':'C1'},{'order_id':2,'customer_id':'C9'}]
# customers=[{'customer_id':'C1','name':'Anna'}]
# assert enrich_orders(orders,customers)==[{'order_id':1,'customer_id':'C1','customer_name':'Anna'},{'order_id':2,'customer_id':'C9','customer_name':None}]
# assert 'customer_name' not in orders[0]

# Task 18: Розбиття списку на пакети
# assert chunk_list([1,2,3,4,5],2)==[[1,2],[3,4],[5]]
# assert chunk_list([],3)==[]
# assert chunk_list([1,2],5)==[[1,2]]

# Task 19: Топ клієнт за виручкою
# data=[{'customer_id':'C2','amount':100},{'customer_id':'C1','amount':60},{'customer_id':'C1','amount':40}]
# assert top_customer(data)=='C1'
# assert top_customer([]) is None
# assert top_customer([{'customer_id':'B','amount':50},{'customer_id':'A','amount':50}])=='A'

# Task 20: Середнє ковзне значення
# assert moving_average([1,2,3,4,5],3)==[2.0,3.0,4.0]
# assert moving_average([10,20],3)==[]
# assert moving_average([5,5,5],1)==[5.0,5.0,5.0]

# Task 21: Останній статус кожного замовлення
# events=[{'order_id':1,'changed_at':'2026-01-01 10:00:00','status':'new'},{'order_id':1,'changed_at':'2026-01-02 10:00:00','status':'paid'},{'order_id':2,'changed_at':'2026-01-01 09:00:00','status':'new'}]
# assert latest_order_status(events)==[events[1],events[2]]

# Task 22: Перевірка схеми CSV
# assert validate_columns(['id','amount'],['id','customer_id','amount'])==['customer_id']
# assert validate_columns(['id','id'],['id'])==[]
# assert validate_columns([],['id','amount'])==['id','amount']

# Task 23: Побудова звіту якості
# rows=[{'order_id':1,'customer_id':'C1','amount':10},{'order_id':2,'customer_id':'','amount':0},{'order_id':1,'customer_id':'C2','amount':'bad'},{'order_id':3,'customer_id':'C3','amount':5}]
# assert quality_report(rows)=={'total_rows':4,'missing_customer_id':1,'invalid_amount':2,'duplicate_order_id':1}

# Task 24: Місячна агрегація
# data=[{'order_date':'2026-01-02','amount':100},{'order_date':'2026-01-20','amount':50},{'order_date':'2026-02-01','amount':70}]
# assert monthly_sales(data)=={'2026-01':150,'2026-02':70}
# assert monthly_sales([])=={}

# Task 25: Перший неповторюваний символ
# assert first_unique_char('swiss') == 'w'
# assert first_unique_char('aabbcc') is None
# assert first_unique_char('Data') == 'D'

# Task 26: Two Sum — індекси
# assert two_sum_indices([2,7,11,15],9) == [0,1]
# assert two_sum_indices([3,2,4],6) == [1,2]
# assert two_sum_indices([3,3],6) == [0,1]

# Task 27: Обертання списку вправо
# assert rotate_right([1,2,3,4,5],2) == [4,5,1,2,3]
# assert rotate_right([1,2],5) == [2,1]
# assert rotate_right([],3) == []

# Task 28: Однорівневе розплющення
# assert flatten_once([[1,2],[3],[4,5]]) == [1,2,3,4,5]
# assert flatten_once([]) == []
# assert flatten_once([[1],[],[2]]) == [1,2]

# Task 29: Топ-N клієнтів
# data=[{'customer_id':'C2','amount':100},{'customer_id':'C1','amount':100},{'customer_id':'C3','amount':50}]
# assert top_n_customers(data,2)==['C1','C2']
# assert top_n_customers(data,5)==['C1','C2','C3']

# Task 30: Злиття двох відсортованих списків
# assert merge_sorted_lists([1,3,5],[2,4,6]) == [1,2,3,4,5,6]
# assert merge_sorted_lists([], [1,2]) == [1,2]
# assert merge_sorted_lists([1,1],[1,2]) == [1,1,1,2]

# Task 31: Перевірка паліндрому
# assert is_palindrome('Never odd or even') is True
# assert is_palindrome('Data Engineering') is False
# assert is_palindrome('Race car') is True

# Task 32: Підрахунок слів
# assert count_words('Paid order paid') == {'paid':2,'order':1}
# assert count_words('') == {}
# assert count_words('A a B') == {'a':2,'b':1}

# Task 33: Безпечне перетворення суми
# assert parse_amount(' 125.50 ') == Decimal('125.50')
# assert parse_amount('0') == Decimal('0')
# assert parse_amount('twelve') is None

# Task 34: Пошук пропущених ID
# assert missing_ids([1,2,4,7],1,7)==[3,5,6]
# assert missing_ids([1,2,3],1,3)==[]
# assert missing_ids([],2,4)==[2,3,4]

# Task 35: Префіксні суми
# assert running_total([2,3,5]) == [2,5,10]
# assert running_total([]) == []
# assert running_total([4,-1,2]) == [4,3,5]

# Task 36: Групування ID за статусом
# data=[{'order_id':1,'status':'paid'},{'order_id':2,'status':'pending'},{'order_id':3,'status':'paid'}]
# assert group_ids_by_status(data)=={'paid':[1,3],'pending':[2]}

# Task 37: Звіт про баланс
# events=[{'type':'credit','amount':100},{'type':'debit','amount':30},{'type':'credit','amount':15}]
# assert calculate_balance(events,50)==135
# assert calculate_balance([],20)==20

# Task 38: Відокремлення валідних рядків
# rows=[{'order_id':1,'amount':10},{'order_id':0,'amount':20},{'order_id':3,'amount':-5}]
# accepted,rejected=split_valid_orders(rows)
# assert accepted==[rows[0]] and rejected==[rows[1],rows[2]]

# Task 39: Найчастіше значення
# assert most_frequent([4,2,4,2,3]) == 2
# assert most_frequent([1,1,2]) == 1
# assert most_frequent([9]) == 9

# Task 40: Пакетування записів
# assert make_batches([1,2,3,4,5],2)==[[1,2],[3,4],[5]]
# assert make_batches([],3)==[]
# assert make_batches([1,2],5)==[[1,2]]

# Task 41: Звірка кількості
# assert reconcile_counts(10,8,2) is True
# assert reconcile_counts(10,8,1) is False

# Task 42: Безпечне перетворення на int
# assert safe_int(' 42 ') == 42
# assert safe_int('-5') == -5
# assert safe_int('4.2') is None
# assert safe_int(None) is None

# Task 43: Витягування домену email
# assert extract_email_domain('User@Example.COM') == 'example.com'
# assert extract_email_domain('bad-email') is None
# assert extract_email_domain('a@@b.com') is None
# assert extract_email_domain('a@') is None

# Task 44: Медіана валідних сум
# data=[{'amount':10},{'amount':30},{'amount':None},{'amount':-5},{'amount':20}]
# assert median_valid_amount(data)==20
# assert median_valid_amount([{'amount':0}]) is None
