number = int(input("Введите число от 1 до 12 для вывода таблицы умножения: "))
for i in range(1, 13):
    print(f"{number} * {i} = {number * i}")

updown = input("введите в какую сторону вести отсчёт: up или down: ")
if updown == "up":
    h = int(input("выберите число до которого вести отсчёт: "))
    for i in range(1, h + 1):
        print(i)
elif updown == "down":
    s = int(input("выберите число меньше 20: "))
    for i in range(20, s - 1, -1):
        print(i)
else:
    print("I don't understand")

numb = int(input("Введите число: "))
while numb <= 5:
    print("Попробуйте ещё раз")
    numb = int(input("Введите число: "))
    if numb >= 5:
        break
print("the last number you entered was: ", numb)

