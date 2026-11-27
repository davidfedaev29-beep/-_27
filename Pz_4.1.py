n = int(input("Введите целое число N (>0): "))

count = 0
digit_sum = 0
temp = n

while temp > 0:
    digit = temp % 10      # получаем последнюю цифру
    digit_sum += digit     # добавляем её к сумме
    count += 1             # увеличиваем количество цифр
    temp //= 10            # отбрасываем последнюю цифру от числа

print("Количество цифр:", count)
print("Сумма цифр:", digit_sum)