#Задание 1
file = open('Numbers.txt', 'w')
file.write('1,2,3,4,5\n')
file.close()
#Задание 2
#Делаем импорт для работы с csv, создаем файл и записываем в него заголовки
import csv

file = open('NewBooks.csv', 'w', encoding='utf-8')
writer = csv.writer(file)
writer.writerow(['Title', 'Author', 'Year'])
writer.writerow(['1984', 'Джордж Оруэлл', 1949])
writer.writerow(['Хоббит', 'Джон Толкин', 1937])
file.close()

#Задание 3
#Просим пользователя ввести сначала название, потом автора, потом год выпуска книги, после открываем файл
#и записываем в него введенные данные с utf-8 кодировкой, чтобы не было проблем с кириллицей
Title = input('Введите название книги: ')
Author = input('Введите автора книги: ')
Year = input('Введите год выпуска книги: ')
file = open('NewBooks.csv', 'a', encoding='utf-8')
writer = csv.writer(file)
writer.writerow([Title, Author, Year])
file.close()
#Добавляем проверку, что результат в файле
file = open('NewBooks.csv', 'r', encoding='utf-8')
for line in file:
    print(line, end='')
file.close()