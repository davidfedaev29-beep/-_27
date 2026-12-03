while True:
    try:
        print("\n--- Задача 2: Наименьшее и наибольшее число ---")
        x = int(input("Введите первое число: "))
        y = int(input("Введите второе число: "))
        z = int(input("Введите третье число: "))

        # Находим наименьшее и наибольшее
        minimum = min(x, y, z)
        maximum = max(x, y, z)

        print(f"Наименьшее число: {minimum}")
        print(f"Наибольшее число: {maximum}")

        # Спрашиваем, хочет ли пользователь продолжить
        choice = input("Хотите ввести другие числа? (да/нет): ").strip().lower()
        if choice != 'да':
            break

    except ValueError:
        print("Ошибка: пожалуйста, вводите целые числа.")