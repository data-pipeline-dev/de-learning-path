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

