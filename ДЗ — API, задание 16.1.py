
import csv
from datetime import datetime
import matplotlib.pyplot as plt

# Открываем CSV-файл и считываем заголовки
filename = 'sitka_weather_07-2018_simple.csv'
with open(filename, encoding='utf-8') as file:
    reader = csv.reader(file)
    header_row = next(reader)
    # Создаем списки для дат и осадков
    dates = []
    precips = []
    # Извлекаем данные из каждой строки
    for row in reader:
        current_date = datetime.strptime(row[2], '%Y-%m-%d')
        precip = float(row[3])
        dates.append(current_date)
        precips.append(precip)

# Построение диаграммы
plt.bar(dates, precips)
plt.title('Осадки в Ситке за июль 2018 года')
plt.xlabel('Дата')
plt.ylabel('Количество осадков')
plt.gcf().autofmt_xdate()
plt.show()