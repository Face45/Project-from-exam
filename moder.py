import chat, sqlite3
from users import change_username, change_password
from datetime import datetime
con = sqlite3.connect('database.db')

cursor = con.cursor()
def moderator_menu(user_id):
    while True:
        print("""==== МЕНЮ МОДЕРАТОРА =====
    1. Открыть общий чат
    2. Изменить имя
    3. Изменить пароль
    4. Заблокировать пользователя
    5. Выдать мут пользователю
    6. Выйти из аккаунта""")
        try:
            operation1 = int(input("Выберите пункт: "))
            if operation1 == 1:
                chat.chat()
                choice = input("Хотите написать сообщение ? ")
                if choice == "да":
                    chat.send_message(user_id)
                else:
                    break
            elif operation1 == 2:
                change_username(user_id)
            elif operation1 == 3:
                change_password(user_id)
            elif operation1 == 4:
                ban_user(user_id)
            elif operation1 == 5:
                mute_user(user_id)
            elif operation1 == 6:
                break
            else:
                print("Такой операции нет")
        except ValueError:
            print("Введите число")

def ban_user(moderator_id):
    get_id = input("Введите айди пользователя: ")
    cursor.execute("""SELECT id, role FROM Users WHERE id = ? """, (get_id,))
    role = cursor.fetchone()
    if role == None:
        print("Такого пользователя не существует")
    else:
        if role[1] == "user":
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            ban_reason = input("Причина бана: ")
            time_ban = input("До какого дня будет действовать блокировку: ")
            con.execute("""UPDATE Users 
                   SET is_banned = 1, ban_reason = ?, ban_until = ? WHERE id = ?""", (ban_reason, time_ban, get_id))
            con.execute("""INSERT INTO Moderation (user_id, moderator_id, type, reason, created_at, expires_at)
             VALUES (?,?,'BAN', ?,?,?)""", (get_id, moderator_id, ban_reason, now, time_ban))
            con.commit()
        elif role[1] == "moderator":
            print("Модератора нельзя забанить")
        elif role[1] == "admin":
            print("Админа забанить нельзя")


def mute_user(moderator_id):
    get_id = input("Введите айди пользователя: ")
    cursor.execute("""SELECT id, role FROM Users WHERE id = ? """, (get_id,))
    role = cursor.fetchone()
    if role == None:
        print("Такого пользователя не существует")
    else:
        if role[1] == "user":
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            mute_reason = input("Причина мута: ")
            time_mute = input("До какого дня будет действовать мут: ")
            con.execute("""UPDATE Users 
                   SET is_muted = 1, mute_until = ? WHERE id = ?""", (time_mute, get_id))
            con.execute("""INSERT INTO Moderation (user_id, moderator_id, type, reason, created_at, expires_at)
             VALUES (?,?,'MUTE', ?,?,?)""", (get_id, moderator_id, mute_reason, now, time_mute))
            print("Мут успешно выдан")
            con.commit()
        elif role[1] == "moderator":
            print("Модератора нельзя замутить")
        elif role[1] == "admin":
            print("Админа нельзя замутить")
