# Ввод размера списка
n = int(input("Введите размер списка N: "))

# Ввод элементов списка
a = []
for i in range(n):
    val = float(input(f"Введите элемент A[{i + 1}]: "))
    a.append(val)

if n > 0:
    # Находим индексы минимального и максимального элементов вручную через цикл
    min_index = 0
    max_index = 0

    for i in range(1, n):
        if a[i] < a[min_index]:
            min_index = i
        if a[i] > a[max_index]:
            max_index = i

    # Меняем местами минимальный и максимальный элементы
    a[min_index], a[max_index] = a[max_index], a[min_index]

print("Список после обмена минимального и максимального элементов:", a)