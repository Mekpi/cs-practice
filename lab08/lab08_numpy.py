import numpy as np

# 1
hours = np.arange(0, 22, 3)
line = np.linspace(0, 1, 5)
zeros = np.zeros(6, dtype=np.int64)
unknown_table = np.full((2, 3), -1)
identity = np.identity(3)

print('hours:', hours)
print('shape:', hours.shape)
print('ndim:', hours.ndim)
print('size:', hours.size)
print('dtype:', hours.dtype)


# 2
print('\n\n')

print("Третий элемент:", hours[2])
print("Последний элемент:", hours[-1])
print("Элементы с индексами 2–5:", hours[2:6])
print("Каждый второй элемент:", hours[::2])
print("В обратном порядке:", hours[::-1])


# 3
print('\n\n')

temperatures = np.array([
    [12, 14, 13, 15],
    [11, 13, 16, 17],
    [10, 12, 15, 18],
])

print("Форма:", temperatures.shape)
print("Число измерений:", temperatures.ndim)
print("Число элементов:", temperatures.size)

print("2-я строка, 3-й столбец:", temperatures[1, 2])

print("Первая строка:", temperatures[0])

print("Последний столбец:", temperatures[:, -1])

print("Первые две строки без первого столбца:\n", temperatures[:2, 1:])

center = temperatures[:2, 1:3]
print("Центральный фрагмент:\n", center)


# 4
print('\n\n')

matrix = np.arange(1, 26).reshape(5, 5)

part1 = matrix[:3, :]
print("Первые три строки:\n", part1)
print("shape:", part1.shape)

part2 = matrix[-2:, :]
print("Последние две строки:\n", part2)
print("shape:", part2.shape)

part3 = matrix[:, :2]
print("Первые два столбца:\n", part3)
print("shape:", part3.shape)

part4 = matrix[1:4, 2:5]
print("Строки 1–3, столбцы 2–4:\n", part4)
print("shape:", part4.shape)

part5 = matrix[-2:, -2:]
print("Угловой блок 2x2:\n", part5)
print("shape:", part5.shape)


# 5
print('\n\n')
changed_hours = hours.copy()
changed_hours[2:5] = 99
changed_hours[::2] = -1

print("changed_hours:", changed_hours)
print("Исходный hours:", hours)
# Метод .copy() нужен для создания независимой копии массива

changed_matrix = matrix.copy()
changed_matrix[1, :] = 0
changed_matrix[:, -1] = -1
changed_matrix[1:4, 1:4] = 100

print("changed_matrix:\n", changed_matrix)
print("Исходная matrix:\n", matrix) 


# 6
print('\n\n')

numbers = np.arange(12)

table = numbers.reshape(3, 4)
transposed = table.T

print("Форма numbers:", numbers.shape)
print("Форма table:", table.shape)
print("Форма transposed:", transposed.shape)
# Произведение новых размеров должно совпадать с количеством элементов в массиве