# Ввод списка A
n = int(input("Введите размер списка N: "))
a = [float(input(f"A[{i+1}]: ")) for i in range(n)]

# Формирование списка B, где каждый элемент B[k] равен сумме элементов A от k до конца
b = [0.0] * n
for k in range(n):
    b[k] = sum(a[k:])

print("Новый список B:", b)