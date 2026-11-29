def get_horizontal_line(length, char="-"):
    """Функция для получения горизонтальной линии заданной длины."""
    return char * length


def get_vertical_line(char="|"):
    """Функция для получения элемента вертикальной линии."""
    return char


def print_framed_word(word):
    """Выводит слово, заключенное в рамку из линий, созданных функциями."""
    padding = 2  # отступы слева и справа от слова
    inner_width = len(word) + (padding * 2)

    # Получаем линии с помощью функций
    horizontal = get_horizontal_line(inner_width, "-")
    vertical = get_vertical_line("|")

    # Верхняя граница рамки
    print(f"+{horizontal}+")

    # Пустая строка с боковыми вертикальными линиями для отступа сверху (по желанию)
    # print(f"{vertical}{' ' * inner_width}{vertical}")

    # Строка со словом
    spaces = " " * padding
    print(f"{vertical}{spaces}{word}{spaces}{vertical}")

    # Нижняя граница рамки
    print(f"+{horizontal}+")


# Пример вызова:
print_framed_word("Python")