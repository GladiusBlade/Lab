def check_card(number):
    number = number.replace(" ", "")

    if not number.isdigit():
        return False

    if len(number) < 2:
        return False

    total = 0
    reverse = number[::-1]

    for i in range(len(reverse)):
        digit = int(reverse[i])

        if i % 2 == 1:
            digit = digit * 2

            if digit > 9:
                digit = digit - 9

        total += digit

    return total % 10 == 0
card = input("Введите номер карты: ")

if check_card(card):
    print("Номер прошёл проверку.")
else:
    print("Номер не прошёл проверку.")