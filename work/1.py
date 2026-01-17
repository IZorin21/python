DAYS_IN_MONTH = {
    1: 31,
    2: 28,  
    3: 31,
    4: 30,
    5: 31,
    6: 30,
    7: 31,
    8: 31,
    9: 30,
    10: 31,
    11: 30,
    12: 31
}

def next_date(day, month, year):
    """Повертає дату наступного дня."""
    day += 1
    if day > (DAYS_IN_MONTH[month] + leap_year(year) if month == 2 else 0):
        day = 1
        month += 1
    if month > 12:
        month = 1
        year += 1
    return day, month, year

def prev_date(day, month, year):
    """Повертає дату попереднього дня."""
    day -= 1
    if day == 0:
        month -= 1
        if month == 0:
            month = 12
            year -= 1
        day = DAYS_IN_MONTH[month] + leap_year(year) if month == 2 else 0
    return day, month, year

def leap_year(year):
    """Перевіряє, чи є рік високосним."""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

def print_date(day, month, year):
    """Виводить дату у форматі ДД.ММ.РРРР."""
    print(f"{day:0>2}.{month:0>2}.{year}")

day, month, year = map(int, input("Введіть дату, напр. 24.09.2022 ->").split("."))

print("Попередня дата - ", end="")
print_date(*prev_date(day, month, year))

print("Наступна дата - ", end="")
print_date(*next_date(day, month, year))