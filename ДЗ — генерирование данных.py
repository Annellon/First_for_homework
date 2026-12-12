import matplotlib.pyplot as plt

from random import choice

#Задание 1

# Первые 5 кубов
x = list(range(1, 6))
y = []
for number in x:
    y.append(number ** 3)
plt.scatter(x, y)
plt.title("Первые 5 кубов")
plt.xlabel("Число")
plt.ylabel("Куб числа")
plt.show()

# Первые 5000 кубов
x = list(range(1, 5001))
y = []
for number in x:
    y.append(number ** 3)
plt.figure()
plt.scatter(x, y, s=1)
plt.title("Первые 5000 кубов")
plt.xlabel("Число")
plt.ylabel("Куб числа")
plt.show()

#Задание 2

x = list(range(1, 5001))
y = []
for number in x:
    y.append(number ** 3)
plt.scatter(x, y, c=y, cmap=plt.cm.Reds, s=1)
plt.title("Цветные кубы")
plt.xlabel("Число")
plt.ylabel("Куб числа")
plt.show()

# Задание 3

class RandomWalk():
    def __init__(self, num_points=5000):
        self.num_points = num_points
        self.x_values = [0]
        self.y_values = [0]
    def fill_walk(self):
        while len(self.x_values) < self.num_points:
            x_direction = choice([1, -1])
            x_distance = choice([0, 1, 2, 3, 4])
            x_step = x_direction * x_distance
            y_direction = choice([1, -1])
            y_distance = choice([0, 1, 2, 3, 4])
            y_step = y_direction * y_distance
            if x_step == 0 and y_step == 0:
                continue
            x = self.x_values[-1] + x_step
            y = self.y_values[-1] + y_step
            self.x_values.append(x)
            self.y_values.append(y)
rw = RandomWalk(5000)
rw.fill_walk()
plt.figure()
plt.plot(rw.x_values, rw.y_values, linewidth=1)
plt.title("Молекулярное движение")
plt.show()