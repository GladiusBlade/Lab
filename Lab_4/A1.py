import random
import time

n = int(input("Введите количество примеров: "))

correct = 0
total_time = 0

for i in range(n):
    a = random.randint(2, 9)
    b = random.randint(2, 9)

    print("Вопрос", i + 1, "/", n)

    start_time = time.time()

    while True:
        try:
            answer = int(input(str(a) + " × " + str(b) + " = "))
            break
        except ValueError:
            print("Пожалуйста, введите целое число!")

    spent = time.time() - start_time
    total_time += spent

    if answer == a * b:
        print("Верно!", "(Время:", round(spent, 1), "сек)")
        correct += 1
    else:
        print("Неверно! Правильно:", a * b,
            "(Время:", round(spent, 1), "сек)")
        
print("=" * 40)
print("СТАТИСТИКА:")
print("=" * 40)

print("Общее время:", round(total_time, 1), "секунд")

if n > 0:
    print("Среднее время на вопрос:",
        round(total_time / n, 1), "сек")
    print("Правильных ответов:", str(correct) + "/" + str(n))
    print("Процент правильных:",
        round(correct / n * 100, 1), "%")