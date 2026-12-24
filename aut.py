import sqlite3, datetime
from datetime import datetime

con = sqlite3.connect('database.db')

cursor = con.cursor() # получаем курсор

def register_user():
    name = input("Введите имя: ").strip()
    password = input("Введите пароль: ").strip()
    if name == "" and password == "":
        print("Пароль или имя не могут быть пустыми")
    else:
        user = (name, password)
        try:
            cursor.execute("INSERT INTO Users (username, password) VALUES (?, ?)", user)
            print(f"Пользователь с ником {name}. Успешно добавлен")
            con.commit()
        except sqlite3.IntegrityError:
            print("Пользователь уже есть")



def login_user():
    name = input("Введите имя: ").strip()
    password = input("Введите пароль: ").strip()
    user = (name, password)
    cursor.execute("""SELECT username, password, is_banned, ban_until, role, id, is_muted
                   FROM Users WHERE username = ? and password = ?""", user)
    name = cursor.fetchone() #Метод fetchone() извлекает строку в виде кортежа значений и возвращает его

    if name:
        print(f"Пользователь найден {name[0]} с ролью {name[4]}")
        if name[2] == 1:
            print(f"Пользователь {name[0]} заблокирован")
            now = datetime.now()
            deadline = datetime.strptime(name[3], "%d/%m/%Y %H:%M")
            print(f"Бан до {deadline}")
            if now < deadline:
                print("Действует блокировка")
                print("Вход запрещен")
            elif now >= deadline:
                cursor.execute("""UPDATE Users
                SET is_banned = 0, ban_reason = NULL, ban_until = NULL
                WHERE username = ?
                 """, (user[0],))
                print("Вход разрешен")
                con.commit()
                return name[4], name[5]
        else:
            print(f"Доступ разрешен")
            return name[4], name[5]
    else:
        print("Неверное имя или неверный пароль")
    con.commit()

