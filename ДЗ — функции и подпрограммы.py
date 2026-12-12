#Создаём функцию для ввода числа и его сохранения
def num ():
    num = int(input ('Введите любое число: '))
    return num
#создаем функцию, которая будет считать до введенного выше числа
def shuffle (num):
    for i in range (1, num + 1):
        print(i)
number = num()
shuffle(number)