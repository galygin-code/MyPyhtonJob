print("Hello world")

def get_sum(a, b) -> int:
    return a + b

float() — преобразует строку (или целое число) в вещественное число;

print(f"{2 ** 0.5:.2f}") # f f-строки делают очень простую вещь — они берут значения переменных, которые есть в текущей области видимости, и подставляют их в строку.
                         # В самой строке вам лишь нужно указать имя этой переменной в фигурных скобках.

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

# Цена одной пачки чипсов
price_one_pack = 90

# Ввод данных от пользователя
user_money = int(input())
chips_count = int(input())

# Рассчитываем стоимость всех упаковок
total_cost = chips_count * price_one_pack

# Рассчитываем остаток денег
remaining_money = user_money - total_cost

print('Стоимость покупки:', total_cost)
print('Остаток денег после покупки:', remaining_money)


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
    x = int(input())
y = int(input())
x2 = int(input())
y2 = int(input())
# Без abs (более громоздко)
if (x - x2 >= -1 and x - x2 <= 1) and (y - y2 >= -1 and y - y2 <= 1):
    print("YES")
else:
    print("NO")


   # Сравнение (англ. comparison). Здесь применимы соотношения «равно» («=»; «==»; «eq»), «не равно» («!=»; «<>»; «ne»), «больше» («>»; «gt»), «больше или равно» («>=»; «ge»), «меньше» («<»; «lt») и «меньше или равно» («<=»; «le»).
#Инкремент (англ. increment; «++») и декремент (англ. decrement; «--») — арифметическое увеличение или уменьшение числа на единицу. Выделено в отдельные операции из-за частого использования с переменными-счётчиками в программировании.
#Сложение (англ. addition; «+») и вычитание (англ. subtraction; «-»).
#Умножение (англ. multiplication; «*»).
#Деление (англ. division; «/»; «\») и получение остатка от деления (англ. modulo; «%»). Некоторые процессоры (например, архитектуры x86) позволяют производить обе эти операции за одну инструкцию.
#Инверсия знака (англ. negation) и получение абсолютного значения (англ. absolute).
#Получение знака. Результатом такой операции обычно является 1 для положительных значений, −1 — для отрицательных и 0 — для нуля.
#Возведение в степень («**»).



name = 'Вова'
print('а' in name)
print('z' not in name)
print('c' is name)
print(f"{123:0 > 9}") # 000000123 (выравнивание по правому краю)
print(f"{123:0 < 9}") # 123000000 (выравнивание по левому краю)
print(f"{123:0**9}") # 000123000 (выравнивание по центру)
tmp = input() + input()
print('фиолетовый' if tmp == 'красныйсиний' or tmp == 'синийкрасный' else 
     'оранжевый' if tmp == 'красныйжелтый' or tmp == 'желтыйкрасный' else
     'зеленый' if tmp == 'синийжелтый' or tmp == 'желтыйсиний' else 'ошибка цвета')
     number = int(input())

if number < 0 or number > 36:
    print("ошибка ввода")
else:
    if number == 0:
        print("зеленый")
    elif 1 <= number <= 10:
        if number % 2 == 0:  # четное
            print("черный")
        else:  # нечетное
            print("красный")
    elif 11 <= number <= 18:
        if number % 2 == 0:  # четное
            print("красный")
        else:  # нечетное
            print("черный")
    elif 19 <= number <= 28:
        if number % 2 == 0:  # четное
            print("черный")
        else:  # нечетное
            print("красный")
    elif 29 <= number <= 36:
        if number % 2 == 0:  # четное
            print("красный")
        else:  # нечетное
            print("черный")



#Внутри строк можно использовать управляющие символы, начинающиеся с \ (бэкслеш):
#\n — переход на новую строку;
#\t — табуляция;
#\r — возврат каретки в начало строки;
#\b — возврат каретки на один символ.
 Общая стоимость = Цена одного x Количество
 z = x * y 