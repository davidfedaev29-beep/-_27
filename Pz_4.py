a = float(input("Введите вещественное число A: "))
n = int(input("Введите целое число N (>0): "))

current_power = 1.0
for i in range(1, n + 1):
    current_power *= a
    print(f"A в степени {i} = {current_power}")