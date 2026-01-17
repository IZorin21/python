# Задача 1: Статистика символів у тексті
#def symbol_statistics(text):
#    """ Повертає статистику символів у тексті бкз врахування регістру.

#    Args:
#        text (str): текст.

#    Returns:
#        dict: Статистика символів тексту у вигляді словника
#    """
#    text = text.lower()
#    stats = {}
#    for char in text:
#        if char.isalpha():  # Лічимо лише літери
#            if char in stats:
#                stats[char] += 1
#            else:
#                stats[char] = 1
#    return stats

#if __name__ == "__main__":
#    text = input("Введіть текст: ")
#    stats = symbol_statistics(text)
#    print(stats)


# Задача 2:

#a = int(input("Введіть a: "))
#b = int(input("Введіть b: "))

#for num in range(a, b + 1):
#    digits = list(map(int, str(num)))
#    even_count = sum(1 for d in digits if d % 2 == 0)
#    odd_count = len(digits) - even_count
#    if even_count == odd_count:
#        print(num)

# Задача 3: Обчислення завтрашньої та вчорашньої дати

#def is_leap(year):
#    """Перевірка, чи рік високосний"""
#    return (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0)

#def days_in_month(month, year):
#    """Повертає кількість днів у місяці з урахуванням високосного року"""
#    if month == 2:
#        return 29 if is_leap(year) else 28
#    if month in [1, 3, 5, 7, 8, 10, 12]:
#        return 31
#    return 30

#def tomorrow(day, month, year):
#    """Обчислює дату завтрашнього дня"""
#    day += 1
#    if day > days_in_month(month, year):
#        day = 1
#        month += 1
#        if month > 12:
#            month = 1
#            year += 1
#    return day, month, year

#def yesterday(day, month, year):
#    """Обчислює дату вчорашнього дня"""
#    day -= 1
#    if day == 0:
#        month -= 1
#        if month == 0:
#            month = 12
#            year -= 1
#        day = days_in_month(month, year)
#    return day, month, year


#if __name__ == "__main__":
#    day = int(input("Введіть день: "))
#    month = int(input("Введіть місяць: "))
#    year = int(input("Введіть рік: "))

#    next_day, next_month, next_year = tomorrow(day, month, year)
#    prev_day, prev_month, prev_year = yesterday(day, month, year)

#    print(f"Завтра буде: {next_day:02d}.{next_month:02d}.{next_year}")
#    print(f"Вчора було: {prev_day:02d}.{prev_month:02d}.{prev_year}")

# Задача 4: 

votes = [1, 3, 2, 2, 2, 5, -1, 4, 4, 2, 5, 3, 1, 2, 4, 2]

# Список партій (1–5)
parties = [1, 2, 3, 4, 5]

# Підрахунок голосів
vote_counts = {p: 0 for p in parties}
for v in votes:
    if v in parties:
        vote_counts[v] += 1

# Загальна кількість дійсних голосів
total_votes = sum(vote_counts.values())

# Створюємо список з (номер партії, голоси, відсоток)
results = []
for p in parties:
    count = vote_counts[p]
    percent = (count / total_votes) * 100 if total_votes > 0 else 0
    results.append((p, count, percent))

# Сортування за спаданням голосів
results.sort(key=lambda x: x[1], reverse=True)

# Вивід
for i, (party, count, percent) in enumerate(results, 1):
    print(f"{i}. Партія №{party} | {count} | {percent:.2f}%")
