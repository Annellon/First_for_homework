number = int(input("Введите первое любое число: "))
number2 = int(input("Введите второе любое число: "))
if number > number2:
    print(number)
    print(number2)
else:
    print(number2)
    print(number)

colour = input("Введите ваш любимый цвет (на английском): ")
if colour.lower() == "red":
    print("I like red too")
else:
    print(f"I don't like {colour}, i prefer red")