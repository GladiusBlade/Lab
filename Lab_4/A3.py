while True:
    packets = input("Введите последовательность из 0 и 1: ")

    if len(packets) >= 5 and all(char in "01" for char in packets):
        break
    else:
        print("Ошибка! Нужно ввести не менее 5 символов,")
        print("состоящих только из 0 и 1.")
total = len(packets)
lost = packets.count("0")

current = 0
maximum = 0

for packet in packets:
    if packet == "0":
        current += 1

        if current > maximum:
            maximum = current
    else:
        current = 0
percent = lost / total * 100

if percent <= 1:
    quality = "отличное"
elif percent <= 5:
    quality = "хорошее"
elif percent <= 10:
    quality = "удовлетворительное"
elif percent <= 20:
    quality = "плохое"
else:
    quality = "критическое состояние сети"

print("Общее количество пакетов:", total)
print("Количество потерянных пакетов:", lost)
print("Длина самой длинной последовательности потерь:", maximum)
print("Процент потерь:", round(percent, 1), "%")
print("Качество связи:", quality)