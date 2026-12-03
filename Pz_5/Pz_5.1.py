def print_horizontal_line(length, char="-"):
    """Возвращает горизонтальную линию заданной длины."""
    return char * length


def print_vertical_line(char="|"):
    """Возвращает символ вертикальной линии."""
    return char


while True:
    print("\n--- Задача 1: Слово в рамке ---")
    word = input("Введите слово для рамки: ").strip()

    if not word:
        print("Ошибка: слово не может быть пустым.")
        continue

    # Создаем рамку на основе длины слова
    padding = 2
    line_length = len(word) + padding * 2

    horizontal = print_horizontal_line(line_length, "-")
    vertical = print_vertical_line("|")

    # Выводим рамку со словом
    print(f"+{horizontal}+")
    print(f"{vertical}{' ' * padding}{word}{' ' * padding}{vertical}")
    print(f"+{horizontal}+")

    choice = input("\nХотите ввести другое слово? (да/нет): ").strip().lower()
    if choice != 'да':
        break