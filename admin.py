import chat
import sqlite3
from users import change_username, change_password, delete_profile
from moder import ban_user, mute_user
con = sqlite3.connect('database.db')

cursor = con.cursor()
def admin_menu(user_id):
    while True:
        print("""==== МЕНЮ АДМИНА =====
    1. Открыть общий чат
    2. Изменить имя
    3. Изменить пароль
    4. Заблокировать пользователя
    5. Выдать мут пользователя
    6. Снять блокировку
    7. Снять мут
    8. Удалить сообщение
    9. Удалить профиль
    10. Изменить роль пользователя
    11. Выйти из аккаунта
    """)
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
                unban_user()
            elif operation1 == 7:
                unmute_user()
            elif operation1 == 8:
                admin_delete_message()
            elif operation1 == 9:
                delete_profile(user_id)
            elif operation1 == 10:
                change_role()
            elif operation1 == 11:
                break
            else:
                print("Такой операции нет")
        except ValueError:
            print("Введите число")

def change_role():
    ch_role = input("Введите роль: ")
    id_user = input("Введите айди пользователя: ")
    cursor.execute("""UPDATE Users 
    SET role = ? WHERE id = ?""", (ch_role, id_user))
    con.commit()
def unmute_user():
    id_user = input("Введите айди пользователя: ")
    cursor.execute("""SELECT id, is_muted FROM Users WHERE id = ?""",(id_user,))
    user = cursor.fetchone()
    if user == None:
        print("Пользователь не найден")
    elif user[1] == 0:
        print("Пользователь не в муте")
    elif user[1] == 1:
        cursor.execute("""UPDATE Users SET is_muted = 0, mute_until = NULL WHERE id = ?""",(id_user,))
        cursor.execute("""UPDATE Moderation SET status = 'COMPLETED' WHERE user_id = ?
        AND type = 'MUTE' AND status = 'ACTIVE'""",(id_user,))
        con.commit()
        print("Мут успешно снят")

def unban_user():
    id_user = input("Введите айди пользователя: ")
    cursor.execute("""SELECT id, is_banned FROM Users WHERE id = ?""", (id_user,))
    user = cursor.fetchone()
    if user == None:
        print("Пользователь не найден")
    elif user[1] == 0:
        print("Пользователь не в бане")
    elif user[1] == 1:
        cursor.execute("""UPDATE Users SET is_banned = 0, ban_until = NULL WHERE id = ?""", (id_user,))
        cursor.execute("""UPDATE Moderation SET status = 'COMPLETED' WHERE user_id = ?
            AND type = 'BAN' AND status = 'ACTIVE'""", (id_user,))
        con.commit()
        print("Бан успешно снят")

def admin_delete_message():
    id_message = input("Введите айди сообщение: ")
    cursor.execute("""SELECT id FROM Messages WHERE id = ?""", (id_message,))
    message = cursor.fetchone()
    if message == None:
        print("Сообщение не существует")
        return
    else:
        cursor.execute("DELETE FROM Messages WHERE id = ?",(id_message,))
        con.commit()
        print("Сообщение успешно удалено")
