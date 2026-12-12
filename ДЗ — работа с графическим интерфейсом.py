import tkinter as tk
#Задание 1
root = tk.Tk()
root.title("Счетчик кликов")
count = 0
def click():
    global count
    count = count + 1
    label.config(text=f"Количество нажатий: {count}")
label = tk.Label(root, text="Количество нажатий: 0")
label.pack()
button = tk.Button(root, text="Нажми меня", command=click)
button.pack()
root.mainloop()

#Задание 2

root = tk.Tk()
root.title("Конвертер температур")
def convert():
    celsius = float(entry.get())
    fahrenheit = celsius * 9 / 5 + 32
    label.config(text=f"Температура по Фаренгейту: {fahrenheit}")
entry = tk.Entry(root)
entry.pack()
button = tk.Button(root, text="Конвертировать", command=convert)
button.pack()
label = tk.Label(root, text="Введите температуру в градусах Цельсия")
label.pack()
root.mainloop()
