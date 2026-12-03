while True:
    try:
        print("\n--- Задача 1: Замена минимального и максимального элементов ---")
        # Ввод списка через пробел
        input_str = input("Введите элементы списка через пробел: ").strip()
        if not input_str:
            print("Список не может быть пустым.")
            continue

        lst = [float(x) if '.' in x or 'e' in x.lower() else int(x) for x in input_str.split()]

        if len(lst) < 2:
            print("В списке должно быть хотя бы 2 элемента.")
            continue

        print(f"Исходный список: {lst}")

        # Находим индексы минимального и максимального элементов
        min_val = min(lst)
        max_val = max(lst)

        min_idx = lst.index(min_val)
        max_idx = lst.index(max_val)

        # Меняем их местами
        lst[min_idx], lst[max_idx] = lst[max_idx], lst[min_idx]

        print(f"Список после обмена min и max: {lst}")

        choice = input("\nХотите проверить еще раз? (да/нет): ").strip().lower()
        if choice != 'да':
            break

    except ValueError:
        print("Ошибка: вводите числа, разделенные пробелами.")