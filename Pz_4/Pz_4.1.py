while True:
    try:
        print("\n--- Задача 1: Степени числа A ---")
        A = float(input("Введите вещественное число A: "))
        N = int(input("Введите целое число N (> 0): "))

        if N <= 0:
            print("Ошибка: N должно быть больше 0.")
            continue

        current_power = A
        i = 1

        # Основной цикл для вывода степеней от 1 до N
        while i <= N:
            print(f"{A} в степени {i} = {current_power}")
            current_power *= A
            i += 1

        # Спрашиваем, повторить ли расчет
        choice = input("Хотите проверить еще раз? (да/нет): ").strip().lower()
        if choice != 'да':
            break

    except ValueError:
        print("Ошибка: пожалуйста, вводите корректные числа.")