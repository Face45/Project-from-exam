import chat, sqlite3
from datetime import datetime
from chat import delete_message, change_message
con = sqlite3.connect('database.db')

cursor = con.cursor()

def user_menu(user_id):
    while True:
        print("""==== МЕНЮ ПОЛЬЗОВАТЕЛЯ =====
    1. Открыть общий чат
    2. Изменить имя
    3. Изменить пароль
    4. Удалить профиль
    5. Удалить свое сообщение
    6. Изменить свое сообщение
    7. Выйти из аккаунта""")
        try:
            operation1 = int(input("Выберите пункт: "))
            if operation1 == 1:
                while True:
                    cursor.execute("""SELECT is_muted, mute_until FROM Users WHERE id = ?""", (user_id,))
                    mute = cursor.fetchone()
                    if mute[0] == 1:
                        now = datetime.now()
                        deadline = datetime.strptime(mute[1], "%Y/%m/%d %H:%M:%S")
                        if now < deadline:
                            chat.chat()
                            print("Вы не можете писать в чат пока действует мут")
                            print(f"Мут до {deadline}")
                            break
                        elif now >= deadline:
                            cursor.execute("""UPDATE Users
                            SET is_muted = 0, mute_until = NULL
                            WHERE id = ?
                             """, (user_id,))
                            cursor.execute("""UPDATE Moderation SET status = 'COMPLETED'
                            WHERE user_id = ?  AND type = 'MUTE' AND status = 'ACTIVE'""", (user_id,))
                            con.commit()
                            break
                    else:
                        print(f"Доступ разрешен к чату")
                        con.commit()
                        chat.send_message(user_id)
                        break
            elif operation1 == 2:
                change_username(user_id)
            elif operation1 == 3:
                change_password(user_id)
            elif operation1 == 4:
                delete_profile(user_id)
                break
            elif operation1 == 5:
                delete_message(user_id)
            elif operation1 == 6:
                change_message(user_id)
            elif operation1 == 7:
                break
            else:
                print("Такой операции нет")
        except ValueError:
            print("Введите число")

def change_username(user_id):
    ch_name = input("Введите новое имя: ")
    ch_name = ch_name.strip()
    if ch_name != "":
        try:
            cursor.execute("""UPDATE Users  
            SET username = ? WHERE id = ?""", (ch_name, user_id))
            con.commit()
            print("Username успешно изменен")
        except sqlite3.IntegrityError:
            print("Имя уже занято")
    else:
        print("Введите не пустое имя")


def change_password(user_id):
    new_password = input("Введите новый пароль: ")
    new_password.strip()
    if new_password != "":
        cursor.execute("""UPDATE Users
        SET password = ? WHERE id = ?""", (new_password, user_id))
        con.commit()
        print("Пароль успешно изменен")
    else:
        print("Вы ввели пустое поле")

def delete_profile(user_id):
    choice = input("Вы действительно хотите удалить профиль ? ")
    choice.strip().lower()
    if choice == "да":
        cursor.execute("""DELETE FROM Messages WHERE user_id = ?""",(user_id,))
        cursor.execute("""DELETE FROM Moderation WHERE user_id OR moderation_id = ?""",(user_id, user_id))
        cursor.execute("""DELETE FROM Users WHERE id = ?""", (user_id,))
        con.commit()
    else:
        print("Удаление отменено")