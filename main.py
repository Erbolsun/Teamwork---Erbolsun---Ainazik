sales = [1200, 850, 430, 2100, 1750]

def calculate_total(sales):
    return sum(sales)

def calculate_average(sales):
    if not sales:
        return 0
    return sum(sales) / len(sales)

def find_max_sale(sales):
    if not sales:
        return None
    return max(sales)

def find_min_sale(sales):
    if not sales:
        return None
    return min(sales)

def calculate_sales_count(sales):
    return len(sales)

total_sales = calculate_total(sales)
average_sales = calculate_average(sales)
max_sale = find_max_sale(sales)
min_sale = find_min_sale(sales)
sales_count = calculate_sales_count(sales)

print(f"Общая сумма продаж: {total_sales}")
print(f"Среднее значение продаж: {average_sales:.2f}")
print(f"Максимальная продажа: {max_sale}")
print(f"Минимальная продажа: {min_sale}")
print(f"Количество продаж: {sales_count}")