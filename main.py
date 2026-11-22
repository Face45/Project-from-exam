from aut import register_user, login_user
from users import user_menu
from moder import moderator_menu
from admin import admin_menu

while True:
    print("""1. Регистрация
2. Вход
3. Выход""")
    try:
        operation = int(input("Выберите пункт: "))
        if operation == 1:
             register_user()
        elif operation == 2:
            result = login_user()
            if result == None:
                print("Неудачный вход")
            else:
                role, id = result
                if role == "user":
                   user_menu(user_id = id)
                elif role == "moderator":
                    moderator_menu(user_id = id)
                elif role == "admin":
                    admin_menu(user_id = id)
        elif operation == 3:
            break
        else:
            print("Такого пункта нет")
    except ValueError:
        print("Введите число")