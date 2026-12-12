import sqlite3 #Импортируем библиотеку для работы с SQLite
with sqlite3.connect('books.db') as db:
    #Создаем курсор и две таблицы: authors и Books
    cursor = db.cursor()
    cursor.execute('''CREATE TABLE IF NOT EXISTS authors(
    Id BIGINT PRIMARY KEY,
    First_Name varchar(50) NOT NULL,
    Last_Name varchar(50) NOT NULL,
    Birth_Date integer NOT NULL,
    Death_year integer,
    Bio TEXT);''')

    cursor.execute('''CREATE TABLE IF NOT EXISTS Books(
    Id BIGINT PRIMARY KEY,
    Title varchar(255) NOT NULL,
    Published_date integer NOT NULL,
    Author_id bigint NOT NULL,
    FOREIGN KEY (Author_id) REFERENCES authors(Id));''')
#Прописываем содержание таблицы авторов
    cursor.execute('''INSERT OR IGNORE INTO authors(Id, First_Name, Last_Name, Birth_Date, Death_year, Bio)
    VALUES(1, 'Джон', 'Толкин', 1892, 1973, 'Джон Рональд Руэл Толкин — английский писатель, 
    филолог и профессор Оксфордского университета. Автор знаменитых произведений «Хоббит» и «Властелин колец».');
    ''')

    cursor.execute('''INSERT OR IGNORE INTO authors(Id, First_Name, Last_Name, Birth_Date, Death_year, Bio)
    VALUES(2, 'Джоан', 'Роулинг', 1965, NULL, 
    'Джоан Кэтлин Роулинг — британская писательница, автор серии романов о Гарри Поттере.');
    ''')

    cursor.execute('''INSERT OR IGNORE INTO authors(Id, First_Name, Last_Name, Birth_Date, Death_year, Bio)
    VALUES(3, 'Джордж', 'Оруэлл', 1903, 1950, 'Джордж Оруэлл — английский писатель, журналист и критик,
    автор знаменитых произведений «1984» и «Скотный двор».');
    ''')

    cursor.execute("""
    INSERT OR IGNORE INTO authors
    (ID, First_Name, Last_Name, Birth_Date, Death_year, Bio)
    VALUES (4, 'Рэй', 'Брэдбери', 1920, 2012, 'Американский писатель-фантаст')
    """)

    cursor.execute("""
    INSERT OR IGNORE INTO authors
    (ID, First_Name, Last_Name, Birth_Date, Death_year, Bio)
    VALUES (5, 'Фёдор', 'Достоевский', 1821, 1881, 'Русский писатель и мыслитель')
    """)

    cursor.execute("""
    INSERT OR IGNORE INTO authors
    (ID, First_Name, Last_Name, Birth_Date, Death_year, Bio)
    VALUES (6, 'Агата', 'Кристи', 1890, 1976, 'Английская писательница, автор детективов')
    """)

    cursor.execute("""
    INSERT OR IGNORE INTO authors
    (ID, First_Name, Last_Name, Birth_Date, Death_year, Bio)
    VALUES (7, 'Фрэнк', 'Герберт', 1920, 1986, 'Американский писатель-фантаст, автор Дюны')
    """)

    cursor.execute("""
    INSERT OR IGNORE INTO authors
    (ID, First_Name, Last_Name, Birth_Date, Death_year, Bio)
    VALUES (8, 'Михаил', 'Булгаков', 1891, 1940, 'Русский писатель и драматург')
    """)

# Добавляем книги / использовал тут более простой способ записи
    cursor.execute("""
    INSERT OR IGNORE INTO Books (Id, Title, Published_date, Author_id)
    VALUES
        (1, 'Властелин колец', 1954, 1),
        (2, 'Хоббит, или Туда и обратно', 1937, 1),
        (3, 'Гарри Поттер и философский камень', 1997, 2),
        (4, 'Гарри Поттер и Тайная комната', 1998, 2),
        (5, '1984', 1949, 3),
        (6, 'Скотный двор', 1945, 3),
        (7, '451 градус по Фаренгейту', 1953, 4),
        (8, 'Марсианские хроники', 1950, 4),
        (9, 'Преступление и наказание', 1866, 5),
        (10, 'Братья Карамазовы', 1880, 5),
        (11, 'Убийство в Восточном экспрессе', 1934, 6),
        (12, 'Десять негритят', 1939, 6),
        (13, 'Дюна', 1965, 7),
        (14, 'Мессия Дюны', 1969, 7),
        (15, 'Мастер и Маргарита', 1966, 8),
        (16, 'Роковые яйца', 1925, 8)
    """)
db.commit()

#Команды, для простого интерфейса, чтобы можно было посмотреть данные в таблицах и добавить новые записи
def show_books():
    Show_books = cursor.execute('''SELECT * FROM Books''').fetchall()
    for book in Show_books:
        print(f"Название: {book[1]}, год: {book[2]}, ID автора: {book[3]}")

def show_authors():
    Show_authors = cursor.execute('''SELECT * FROM authors''').fetchall()
    for author in Show_authors:
        print(f"Имя: {author[1]}, Фамилия: {author[2]}, Год рождения: {author[3]}, Год смерти: {author[4]}")

def add_book():
    add_book = input("Хотите добавить книгу? (да/нет): ")
    if add_book.lower() == "да":
        title = input("Введите название книги: ")
        published_date = int(input("Введите год публикации: "))
        author_id = int(input("Введите ID автора: "))
        book_id = int(input("Введите ID книги: "))
        cursor.execute('''INSERT INTO Books (Id, Title, Published_date, Author_id) 
                        VALUES (?, ?, ?, ?)''', (book_id, title, published_date, author_id))
        db.commit()
        print("Книга успешно добавлена!")

def add_author():
    add_author = input("Хотите добавить автора? (да/нет): ")
    if add_author.lower() == "да":
        first_name = input("Введите имя автора: ")
        last_name = input("Введите фамилию автора: ")
        birth_date = int(input("Введите год рождения автора: "))
        death_year_input = input("Введите год смерти автора (оставьте пустым, если автор жив): ")
        death_year = int(death_year_input) if death_year_input else None
        bio = input("Введите биографию автора: ")
        author_id = int(input("Введите ID автора: "))
        cursor.execute('''INSERT INTO authors (Id, First_Name, Last_Name, Birth_Date, Death_year, Bio) 
                        VALUES (?, ?, ?, ?, ?, ?)''', (author_id, first_name, last_name, birth_date, death_year, bio))
        db.commit()
        print("Автор успешно добавлен!")

#Простое меню программы
print("Меню программы:")
print("1) Отобразить данные об авторах")
print("2) Отобразить данные о книгах")
print("3) Добавить нового автора")
print("4) Добавить новую книгу")

choice = input("Введите соответствующее число (1-4): ")
if choice == "1":
    show_authors()
elif choice == "2":
    show_books()
elif choice == "3":
    add_author()
elif choice == "4":
    add_book()
else:
    print("Введено неверное значение")
