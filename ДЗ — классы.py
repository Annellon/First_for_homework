import math #Нужен для третьего задания
# Задание 1
# Создаем класс книжки и заполняем его атрибутами
class Book():
    def __init__(self, author, title, year):
        self.author = author
        self.title = title
        self.year = year
        #Считаем возраст книги
    def get_age(self):
        age = 2026 - self.year
        return age
#Вводим информацию о книжках и выводим ее с данными и возрастом книжки
book1 = Book("Оруэлл", "1984", 1949)
book2 = Book("Замятин", "МЫ", 1921)
print(book1.title, book1.author, book1.get_age())
print(book2.title, book2.author, book2.get_age())

#Задание 2
#Создаем класс ресторана и наполняем его атрибутами
class Restaurant():
    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        #Создаем функцию, которая будет обращаться к имени и кухне ресторана
    def describe_restaurant(self):
        print("Ресторан:" , self.restaurant_name)
        print("Основная кухня:" , self.cuisine_type)
        #Создаем функцию, которая будет говорить, что ресторан открыт (Наверное, она должна говорить и что он закрыт)
    def open_restaurant(self):
        print("Ресторан открыт!")
#Пишем свой ресторан и через методы выводим информацию пользователю
my_restaurant = Restaurant("Семь островов", "Индийская кухня")
my_restaurant.describe_restaurant()
my_restaurant.open_restaurant()

# Задание 3
# Создаем класс
class Shape():
    def area(self):
        pass
    #Создаем наследованный класс прямоугольника и задаем ему атрибуты для формулы
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        #Пишем формулу через атрибуты и возвращаем её
        return self.width * self.height
#Создаем наследованный класс круга и задаем ему атрибут
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        #Пишем формулу круга через атрибут радиуса и импорт числа пи
        return math.pi * self.radius**2
#это я проверку добавил, чтобы понятно было работает import math или нет
circle1 = Circle(5)
circle2 = Circle(10)
print(circle1.area())
print(circle2.area())