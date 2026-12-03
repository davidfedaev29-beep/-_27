while True:
    try:
        print("\n--- Задача 2: Количество и сумма цифр числа ---")
        N = int(input("Введите целое число N (> 0): "))

        if N <= 0:
            print("Ошибка: N должно быть больше 0.")
            continue

        temp = N
        count = 0
        total_sum = 0

        # Цикл для подсчета количества и суммы цифр
        while temp > 0:
            digit = temp % 10  # Получаем последнюю цифру
            total_sum += digit  # Добавляем к сумме
            count += 1  # Увеличиваем счетчик цифр
            temp //= 1  # Убираем последнюю цифру из числа

        print(f"Число: {N}")
        print(f"Количество цифр: {count}")
        print(f"Сумма цифр: {total_sum}")

        # Спрашиваем, повторить ли расчет
        choice = input("Хотите проверить еще раз? (да/нет): ").strip().lower()
        if choice != 'да':
            break

    except ValueError:
        print("Ошибка: пожалуйста, вводите целые числа.")