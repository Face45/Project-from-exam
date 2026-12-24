import sqlite3, datetime
from datetime import datetime


con = sqlite3.connect('database.db')

cursor = con.cursor()

def chat():
    cursor.execute("""SELECT Users.username, Messages.message, Messages.created_at
    FROM Users
    JOIN Messages ON Users.id = Messages.user_id
    ORDER BY Messages.created_at
    """)
    for message in cursor.fetchall():
        print(f"Пользователь {message[0]}: {message[1]} - {message[2]}")

def send_message(user_id):
    while True:
        chat()
        choice = input("Хотите написать сообщение? ")
        if choice == "да":
            message = input("Введите сообщение: ")
            now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            if message != "":
                cursor.execute("""INSERT INTO Messages (user_id, message, created_at) VALUES (?, ?, ?)""", (user_id, message, now))
                con.commit()
            else:
                print("Введите  непустое сообщение")
        else:
            break

def delete_message(user_id):
    id_message = input("Введите айди сообщения: ")
    cursor.execute("""SELECT id, user_id FROM Messages WHERE id = ? AND user_id = ?""", (id_message, user_id))
    message = cursor.fetchone()
    if message == None:
        print("Сообщение не существует")
        return
    else:
        cursor.execute("DELETE FROM Messages WHERE id = ? AND user_id = ?",(id_message, user_id))
        con.commit()
        print("Сообщение успешно удалено")

def change_message(user_id):
    chat()
    message_id = input("Введите айди сообщения: ")
    cursor.execute("""SELECT id, user_id, created_at FROM Messages WHERE id = ? AND user_id = ?""", (message_id, user_id))
    message = cursor.fetchone()
    if message == None:
        print("Сообщение не существует")
        return
    else:
        new_message = input("Введите новое сообщение: ")
        if new_message.strip() == "":
            print("Сообщение не может быть пустым")
        else:
            cursor.execute("UPDATE Messages SET message = ? WHERE id = ? AND user_id = ?",(new_message, message_id, user_id))
            con.commit()
            print("Сообщение успешно изменено")
