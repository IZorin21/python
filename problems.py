#task 1

#def sum_of_digits(n):
#    """Повернути суму цифр менших 5 для позитивного цілого числа `n`.
#    Якщо таких цифр немає, повернути 0."""
#    c = 0
#    while n > 0:
#        digit = n % 10
#        if digit < 5:
#            c = c + digit
#        n //= 10
#    return c


#task 2

#def primes(a, b):
#    """Повернути список простих чисел на відрізку від 'a' до 'b'."""
#    res = []
#    for i in range(a, b + 1):
#        c = 0
#        for j in range(1, i + 1):
#            if i % j == 0:
#                c += 1
#        if c == 2:
#            res.append(i)
#    return res


#task 3

#def first_vacant_row(seats):
#    max_count = 0
#    max_row = 0
#    for row_index, row in enumerate(seats):
#        available_seats_count = row.count(0)
#        if available_seats_count > max_count:
#            max_row = row_index + 1
#            max_count = available_seats_count

#    if max_count == 0:
#        return 0, 0
#    return max_row, max_count


#task 4 

#def min_pair(nums):
#    """Повернути мінімальну суму сусідніх 2-х чисел у списку 'nums'."""
#    min_sum = nums[0] + nums[1]
#    for i in range(len(nums) - 1):
#        min_sum = min(min_sum, nums[i] + nums[i + 1])
#    return min_sum


#task 5

#def non_negatives(nums):
#    i = 0
#    while i < len(nums):
#        if nums[i] < 0:
#            del nums[i]
#        else:
#            i += 1
#    return nums


#task 6

#def avg(a, b):
#    """Повернути середнє геометричне чисел 'a' та 'b'."""
#    if a < 0 or b < 0:
#        raise ValueError("Середнє геометричне визначене лише для невід'ємних чисел.")
#    return (a * b) ** 0.5


#try:
#    a = float(input("a = "))
#    b = float(input("b = "))

#    c = avg(a, b)

#except ValueError as ve:
#    print(f"Помилка: {ve}")

#except Exception as e:
#    print(f"Невідома помилка: {e}")

#else:
#    print(f"Середнє геометричне = {c:.2f}")

#task 7

#def unemployment_rate(unemployed, employed):
#    """Повернути рівень безробіття (РБ) як частку від 1."""
#    if unemployed < 0 or employed < 0:
#        raise ValueError("Кількість людей не може бути від'ємною.")
#    if unemployed + employed == 0:
#        raise ZeroDivisionError("Зайнятих та безробітних одночасно не може бути нуль.")
#    return unemployed / (unemployed + employed)


#try:
#    unemployed = int(input("Введіть кількість безробітних (людей): "))
#    employed = int(input("Введіть кількість зайнятих (людей): "))

#    rate = unemployment_rate(unemployed, employed)

#except ValueError as ve:
#    print(f"Помилка: {ve}")

#except ZeroDivisionError as zde:
#    print(f"Помилка: {zde}")

#except Exception as e:
#    print(f"Невідома помилка: {e}")

#else:
#    print(f"Рівень безробіття = {rate:.1%}")


"""
Помилки (номери рядків через пробіл, цей рядок - №2): !!!
"""


def power(x, y=2):
    """Повернути x^y."""
    if y < 0:
        raise ValueError("Степінь не може бути від’ємною")
    if y == 0:
        return 1
    return x * power(x, y - 1)

try:
    x = int(input("x="))
    y = int(input("y="))
    print(power(x, y))

except ValueError as e: 
    print("Помилка введення:", e)

except RecursionError:
    print("Помилка: занадто велике значення степеня")