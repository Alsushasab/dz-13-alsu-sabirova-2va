#ЗАДАЧА №1
# Вычитание двух чисел
subtract = lambda x, y: x - y
print(subtract(10, 3))        # 7

# Остаток от деления
modulo = lambda x, y: x % y
print(modulo(17, 5))          # 2

# Возведение в степень
power = lambda x, y: x ** y
print(power(2, 3))            # 8

# Проверка, что число положительное
is_positive = lambda x: x > 0
print(is_positive(5))         # True
print(is_positive(-3))        # False


#ЗАДАЧА №2
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 1. Квадраты всех чисел
squares = list(map(lambda x: x ** 2, numbers))
print(squares)  # [1, 4, 9, 16, 25, 36, 49, 64, 81, 100]

# 2. Только нечётные числа
odd = list(filter(lambda x: x % 2 != 0, numbers))
print(odd)  # [1, 3, 5, 7, 9]

# 3. Только числа, кратные 3
multiples_of_3 = list(filter(lambda x: x % 3 == 0, numbers))
print(multiples_of_3)  # [3, 6, 9]

# 4. Преобразовать числа в строки
strings = list(map(lambda x: str(x), numbers))
print(strings)  # ['1', '2', '3', '4', '5', '6', '7', '8', '9', '10']

# 5. Кубы чётных чисел
even_cubes = list(map(lambda x: x ** 3, filter(lambda x: x % 2 == 0, numbers)))
print(even_cubes)  # [8, 64, 216, 512, 1000]


#ЗАДАЧА №3
from functools import reduce

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

# 1. Произведение всех чисел
product = reduce(lambda x, y: x * y, numbers)
print(product)  # 3628800

# 2. Минимальное число
minimum = reduce(lambda x, y: x if x < y else y, numbers)
print(minimum)  # 1

# 3. Объединить список строк в одну строку
words = ["Привет", " ", "мир", "!"]
sentence = reduce(lambda x, y: x + y, words)
print(sentence)  # "Привет мир!"

# 4. Факториал числа n
n = 5
factorial = reduce(lambda x, y: x * y, range(1, n + 1))
print(factorial)  # 120

"""
Для этой конкретной задачи генератор списка лучше всего — он компактный, читается как обычное предложение ("сумма квадратов положительных чисел").
Map/filter полезны для простых одношаговых операций, а цикл — когда логика становится слишком сложной для встроенных функций.
"""
