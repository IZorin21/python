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


#"""
#Помилки (номери рядків через пробіл, цей рядок - №2): !!!
#"""

#def power(x, y=2):
#    """Повернути x^y."""
#    if y < 0:
#        raise ValueError("Степінь не може бути від’ємною")
#    if y == 0:
#        return 1
#    return x * power(x, y - 1)

#try:
#    x = int(input("x="))
#    y = int(input("y="))
#    print(power(x, y))

#except ValueError as e: 
#    print("Помилка введення:", e)

#except RecursionError:
#    print("Помилка: занадто велике значення степеня")


#task 8

#"""
#Помилки (номери рядків через пробіл, цей рядок - №2): 8 14 17 18
#"""

# Наведено список ПІБ. Знайдіть найпоширеніше по-батькові.
# Якщо немає по-батькові, людина не враховується в розрахунку.

#try:
#    n = int(input("Введіть кількість людей: "))

#    middle_names = {}
#    count = 0  # кількість людей у розрахунку

#    for i in range(n):
#        fio = input("Введіть ПІБ через пробіл: ").split()
#        try:
#            middle_name = fio[2]
#            middle_names[middle_name] = middle_names.get(middle_name, 0) + 1
#            count += 1
#        except IndexError:
#            pass  # немає по-батькові — не враховуємо

#    if count == 0:
#        raise IndexError

#    print(sorted(middle_names.items(), key=lambda item: item[1])[-1][0])
#    print("Людей брало участь у розрахунку:", count)

#except ValueError:
#    print("Помилка: кількість людей має бути числом")

#except IndexError:
 #   print("Помилка: немає людей з по-батькові")


#Task 9

#"""
#Помилки (номери рядків через пробіл, цей рядок - №2): 10 13 14 21
#"""

#def f(x):
#    """Повернути значення функції.

#    Функція не обробляє винятки.
#    """
#    return x**2 / (x + 2) - 3


#try:
    #k = int(input("Введіть межу інтервалу [-k; k]: "))
    #h = float(input("Введіть крок: "))

    #if h == 0:
    #    raise ValueError

    #x = -k
    #print("x".rjust(10), "f(x)".rjust(10))

    #while x <= k:
   #     try:
  #          print(f"{x:10.2f} {f(x):10.2f}")
 #       except ZeroDivisionError:
#            print(f"{x:10.2f} {'-':>10}")

#        x += h

#except ValueError:
#    print("Помилка: некоректне введення даних")


#Task 10 

#"""
#Помилки (номери рядків через пробіл, цей рядок - №2): 25 26 34
#"""

# Програма містить словник результатів НМТ іспит = бал.
# Дізнайтеся, чи заявник зможе вступити, якщо вам потрібно здати
# Усі ці іспити не менше мінімальної кількості балів.

#min_grades = {"Історія": 180, "Математика": 185, "Українська мова": 175}

#print(
#    """Щоб визначити можливість вступу, необхідна інформація про вас.

#Щоб ввести іспит і бали, введіть їх через |: Історія | 140.
#Щоб завершити введення, натисніть кнопку Enter.
#"""
#)

#exams = {}

#while True:
#    line = input("").strip()
#    if line == "":
#        break
#    try:
#        exam, grade = [x.strip() for x in line.split("|")]
#        exams[exam] = int(grade)
#    except ValueError:
#        print("Помилка введення. Формат: Іспит | бал")

#print("Ваші іспити:")
#for i, (exam, grade) in enumerate(exams.items(), start=1):
#    print(f"{i}) {exam} {grade}")

#ok = False
#try:
#    for exam_name, min_grade in min_grades.items():
#        if exams[exam_name] < min_grade:
#            break
#    else:
#        ok = True
#except KeyError:
#    ok = False

#print("Ви можете вступити до нас!" if ok else "На жаль...")


#task 11

#"""
#Помилки (номери рядків через пробіл): 14 20
#"""


#class NoMoneyToWithdrawError(Exception):
#    pass


#class PaymentError(Exception):
#    pass


#def print_accounts(accounts):
#    """Друк акаунтів."""
#    print(f"Список клієнтів ({len(accounts)}): ")
#    for i, (name, value) in enumerate(accounts.items(), start=1):
#        print(f"{i}. {name} {value}")


#def transfer_money(accounts, account_from, account_to, value):
#    """Виконати переказ грошей з одного рахунку на інший."""
#    try:
        # перевірка існування рахунків
#        if account_from not in accounts or account_to not in accounts:
#            raise PaymentError("Рахунок не знайдено")

        # перевірка коштів
#        if accounts[account_from] < value:
#            raise NoMoneyToWithdrawError("Недостатньо коштів")
#
#        # збереження початкових станів (транзакція)
#        balance_from = accounts[account_from]
#        balance_to = accounts[account_to]
#
#        # виконання переказу
#        accounts[account_from] -= value
#        accounts[account_to] += value
#
#    except NoMoneyToWithdrawError:
#        raise

#    except Exception:
#        # відкат транзакції
#        accounts[account_from] = balance_from
#        accounts[account_to] = balance_to
#        raise PaymentError("Помилка під час переказу")


#if __name__ == "__main__":
#    accounts = {
#        "Василь Іванов": 100,
#        "Іван Васильєв": 1500,
#        "Петро Бондаренко": 400
#    }
#    print_accounts(accounts)

#    payment_info = {
#        "account_from": "Василь Іванов",
#        "account_to": "Іван Васильєв"
#    }

#    print("Переказ від {account_from} для {account_to}...".
#          format(**payment_info))

#    try:
#        payment_info["value"] = int(input("Сума = "))
#        transfer_money(accounts, **payment_info)
#        print("OK!")

#    except ValueError:
#        print("Помилка: сума має бути числом")

#    except NoMoneyToWithdrawError:
#        print("Помилка: недостатньо коштів")

#    except PaymentError as e:
#        print("Помилка переказу:", e)

#    print_accounts(accounts)


#task 12

#"""
#Створити систему реєстрації користувача з перевіркою даних.
#Використати власні винятки для різних типів помилок.
#"""


#class ValidationError(Exception):
#    """Базовий клас для помилок валідації."""
#    pass


#class InvalidEmailError(ValidationError):
#    """Виняток для невалідної електронної пошти."""
#    pass


#class WeakPasswordError(ValidationError):
#    """Виняток для слабкого пароля."""
#    pass


#class InvalidAgeError(ValidationError):
#    """Виняток для невалідного віку."""
#    pass


#def validate_email(email):
#    """Перевірити формат електронної пошти."""
#    if "@" not in email or "." not in email:
#        raise InvalidEmailError("Некоректний формат email")


#def validate_password(password):
#    """Перевірити надійність пароля."""
#    if len(password) < 8:
#        raise WeakPasswordError("Пароль має містити щонайменше 8 символів")
#    if not any(ch.isdigit() for ch in password):
#        raise WeakPasswordError("Пароль має містити хоча б одну цифру")


#def validate_age(age):
#    """Перевірити вік користувача."""
#    if age < 14 or age > 120:
#        raise InvalidAgeError("Вік має бути від 14 до 120 років")


#def register_user(email, password, age):
#    """Зареєструвати користувача після валідації."""
#    validate_email(email)
#    validate_password(password)
#    validate_age(age)

#    return {
#        "email": email,
#        "age": age
#    }


#if __name__ == "__main__":
#    print("=== Реєстрація користувача ===")

#    email = input("Email: ")
#    password = input("Пароль: ")
#    age_str = input("Вік: ")

#    try:
#        age = int(age_str)
#        user = register_user(email, password, age)
#        print("Реєстрація успішна!")
#        print("Дані користувача:", user)

#    except InvalidEmailError as e:
#        print("Помилка email:", e)

#    except WeakPasswordError as e:
#        print("Помилка пароля:", e)

#    except InvalidAgeError as e:
#        print("Помилка віку:", e)

#    except ValueError:
#        print("Вік повинен бути цілим числом")

#    except ValidationError:
#        print("Помилка валідації даних")



#last task 13

"""
Помилки (номери рядків через пробіл): 14 20
"""  
# Документируем потенциальные места ошибок:
# 14 - функция transfer_money (может возникнуть KeyError или NoMoneyToWithdrawError)
# 20 - ввод суммы пользователем (ValueError при неверном формате)

# --- СОЗДАЕМ СОБСТВЕННЫЕ ВИНЯТКИ ---
class NoMoneyToWithdrawError(Exception):
    pass  # Власний виняток, если на счету недостаточно денег

class PaymentError(Exception):
    pass  # Власний виняток для любых других ошибок переказа

# --- ФУНКЦИЯ ДЛЯ ВЫВОДА РАХУНКОВ ---
def print_accounts(accounts):
    """Печатает список всех аккаунтов и их балансы"""
    print(f"Список клієнтів ({len(accounts)}): ")  # Выводим количество клиентов
    for i, (name, value) in enumerate(accounts.items(), start=1):  
        # Перебираем словарь accounts, получаем индекс, имя и баланс
        print(f"{i}. {name} {value}")  # Выводим красиво: 1. Имя Баланс

# --- ФУНКЦИЯ ПЕРЕВОДА ДЕНЕГ ---
def transfer_money(accounts, account_from, account_to, value):
    """Выполнить перевод value денег с account_from на account_to с проверкой ошибок"""
    try:
        # --- Проверяем, что оба счета существуют ---
        if account_from not in accounts or account_to not in accounts:
            raise PaymentError("Рахунок не знайдено")  # Ошибка, если счетов нет

        # --- Проверяем, что на счету отправителя достаточно денег ---
        if accounts[account_from] < value:
            raise NoMoneyToWithdrawError("Недостатньо коштів")  # Недостаточно средств

        # --- СОХРАНЯЕМ НАЧАЛЬНЫЕ БАЛАНСЫ (для транзакции/отката) ---
        balance_from = accounts[account_from]
        balance_to = accounts[account_to]

        # --- ВЫПОЛНЯЕМ ПЕРЕВОД ---
        accounts[account_from] -= value  # Снимаем деньги с отправителя
        accounts[account_to] += value    # Добавляем деньги получателю

    except NoMoneyToWithdrawError:  # Если недостаточно денег
        raise  # Пробрасываем дальше, чтобы main обработал

    except Exception:  # Ловим любую другую ошибку
        # --- ОТКАТ ТРАНЗАКЦИИ ---
        accounts[account_from] = balance_from  # Восстанавливаем баланс отправителя
        accounts[account_to] = balance_to      # Восстанавливаем баланс получателя
        raise PaymentError("Помилка під час переказу")  # Генерируем общий PaymentError

# --- ОСНОВНОЙ БЛОК ПРОГРАММЫ ---
if __name__ == "__main__":
    # --- ИНИЦИАЛИЗАЦИЯ СЧЕТОВ ---
    accounts = {
        "Василь Іванов": 100,
        "Іван Васильєв": 1500,
        "Петро Бондаренко": 400
    }  # Словарь: Имя клиента -> баланс

    print_accounts(accounts)  # Показываем счета перед переводом

    # --- ДАННЫЕ ПЕРЕВОДА ---
    payment_info = {
        "account_from": "Василь Іванов",  # Счет отправителя
        "account_to": "Іван Васильєв"     # Счет получателя
    }

    # Красивое сообщение о том, кто переводит кому
    print("Переказ від {account_from} для {account_to}...".
          format(**payment_info))

    try:
        # --- ВВОД СУММЫ ---
        payment_info["value"] = int(input("Сума = "))  # Преобразуем в int, может быть ValueError

        # --- ВЫЗОВ ФУНКЦИИ ПЕРЕВОДА ---
        transfer_money(accounts, **payment_info)  # **payment_info распаковывает словарь
        print("OK!")  # Если перевод успешен, выводим подтверждение

    # --- ОБРАБОТКА ОШИБОК ---
    except ValueError:  # Если пользователь ввел не число
        print("Помилка: сума має бути числом")

    except NoMoneyToWithdrawError:  # Если на счету недостаточно денег
        print("Помилка: недостатньо коштів")

    except PaymentError as e:  # Любая другая ошибка при переводе
        print("Помилка переказу:", e)

    # --- ВЫВОД СОСТОЯНИЯ СЧЕТОВ ПОСЛЕ ПЕРЕВОДА ---
    print_accounts(accounts)  # Проверяем, что транзакция корректно прошла или откатилась
