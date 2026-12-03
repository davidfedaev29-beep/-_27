while True:
    try:
        print("\n--- Задача 2: Формирование списка B ---")
        input_str = input("Введите элементы списка A через пробел: ").strip()
        if not input_str:
            print("Список не может быть пустым.")
            continue

        A = [float(x) if '.' in x or 'e' in x.lower() else int(x) for x in input_str.split()]
        N = len(A)

        B = []
        # Проходим по индексам от 0 до N-1 (что соответствует K от 1 до N)
        for k in range(N):
            # Суммируем срезы от текущего индекса до конца списка
            b_k = sum(A[k:])
            B.append(b_k)

        print(f"Список A: {A}")
        print(f"Список B: {B}")

        choice = input("\nХотите проверить еще раз? (да/нет): ").strip().lower()
        if choice != 'да':
            break

    except ValueError:
        print("Ошибка: вводите числа, разделенные пробелами.")