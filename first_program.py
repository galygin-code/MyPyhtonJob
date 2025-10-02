print("Hello world")


def get_sum(a, b) -> int:
    return a + b


print(get_sum(5, 7))

import this

print("Привет,", input())

variable_name = input()

print("Дима", variable_name)

city = "Тула"
print(city, "- Мой Город")
name = "Алеша"
city = "Тула"
print("Меня зовут", name, ".", city, "- мой город!")
print("Как тебя зовут?")

name = input()
print("Привет,", name)

name = "Timur"

print("Привет,", name)
name1 = "Тимур"
name2 = name1
name1 = "Гвидо"

print(name1)
print(name2)

first = input()
second = input()

print("I am", first, "and", second)

name_1 = input()  # принимаем имя первого человека
print("Привет,", name_1, "!")  # делаем первый вывод

name_2 = input()  # принимаем имя второго человека
print("Здравствуйте,", name_2, ".")  # делаем второй вывод

num = int(input())
num = num%10
num2 = (num//10)%10
num3 = (num//100)%10
num4 = (num//10**(n-3)%10)
num5 = (num//10**(n-2)%10)
num6 = (num//10**(n-1))
print(num6,num5,num4,num3,num2,num,)
num = int(input())
last_digit = num % 10
first_digit = num // 10

print('Число десятков =', first_digit)
print('Число единиц =', last_digit)

# Получаем входное число
number = input("Введите число: ")

# Инициализируем переменные
sum_digits = 0
product_digits = 1

# Вычисляем сумму и произведение цифр
for digit in number:
    num = int(digit)
    sum_digits += num
    product_digits *= num

# Выводим результат
print(f"Сумма цифр = {sum_digits}")
print(f"Произведение цифр = {product_digits}")
# С abs
x, y = int(input()), int(input())

x2, y2 = int(input()), int(input())


# Проверка условия хода короля
if abs(x - x2) <= 1 and abs(y - y2) <= 1:
    print("YES")
else:
    print("NO")
    grade = int(input('Введите вашу отметку: '))

if grade >= 90:
    print(5)
elif grade >= 80:
    print(4)
elif grade >= 70:
    print(3)
elif grade >= 60:
    print(2)
else:
    print(1)