while True:
    print("\n--- Задача 1: Удаление подстроки ---")
    s = input("Введите строку S: ")
    s0 = input("Введите подстроку S0 для удаления: ")

    # Метод replace с аргументом 3 заменяет (удаляет) только первое вхождение
    if s0 in s:
        result = s.replace(s0, "", 1)
    else:
        result = s

    print(f"Результат: {result}")

    choice = input("\nХотите проверить еще раз? (да/нет): ").strip().lower()
    if choice != 'да':
        break





