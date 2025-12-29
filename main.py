import json
import sys

def read_json():
    with open("users.json", "r", encoding="utf-8") as file:
        return json.load(file)

def write_json(data):
    with open("users.json", "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def is_admin(user_found):
    return user_found["role"] == "admin"

permissions = {
    "admin":{
        "view_user",
        "change_name",
        "change_password",
        "delete_user",
        "change_roles",
        "change_status",
        "view_profile",
    },
    "moderator":{
        "view_user",
        "change_name",
        "change_password",
        "change_status",
        "view_profile",
    },
    "user":{
        "view_profile",
        "change_name",
        "change_password"
    }

}

def has_permission(user, action):
    role = user["role"]
    return action in permissions.get(role, set())

def view_profile(user_found):
    print("\n========= ВАШ ПРОФИЛЬ =========")
    print(f"ID: {user_found['id']}")
    print(f"Логин: {user_found['login']}")
    print(f"Возраст: {user_found['age']}")
    print(f"Роль: {user_found['role']}")
    print(f"Статус: {user_found['status']}")
    print("===============================\n")

def view_user(user_found):
    if not has_permission("view_user"):
        print("У вас нет прав на выполнение команды")
        return
    data = read_json()
    available_user = [user for user in data["users"] if user["status"] == "available"]
    if not available_user:
        print("Нет доступных пользователей для просмотра")
        return
    for user_d in available_user:
        print("--------------------------------")
        print("id - ", user_d["id"])
        print("name - ", user_d["login"])
        print("age - ", user_d["age"])
        print("status - ", user_d["status"])
        print("role - ", user_d["role"])
        print("--------------------------------")
        continue

def change_name(user_found):
    while True:
            data = read_json()
            print("-------------------")
            print("Введите новое имя")
            print("-------------------")
            new_login = input("input: ")
            for user_d in data["users"]:
                if user_d["login"] == new_login:
                    print("Имя занято, придумайте другое")
                    continue
            if len(new_login) <4:
                print("Имя слишком короткое")
            else:
                user_found["login"] = new_login
                write_json(data)
                print("-------------------")
                print("Изменения сохранены")
                print("-------------------")
                break

def change_password(user_found):
    while True:
            data = read_json()
            print("--------------------")
            print("Введите новый пароль")
            print("--------------------")
            new_password = input("input: ")
            if len(new_password) < 4:
                print("Пароль слишком короткий")
                continue
            elif user_found["password"] == new_password:
                print("Пароли совпадают")
                continue
            else:
                user_found["password"] = new_password
                write_json(data)
                print("-------------------")
                print("Изменения сохранены")
                print("-------------------")
                break

def delete_user(user_found):
    while True:
        if not has_permission(user_found, "delete_user"):
            print("У вас нет прав на выполнения команды")
            return
        data = read_json()
        view_user()
        try:
            print("Введите id пользователя которого хотите удалить")
            removal = int(input("input: "))
        except ValueError:
            print("Введите цифру!")
            continue
        if removal == 1:
                print("Нельзя удалить Админа!")
                continue
        for user_d in data["users"]:
            if user_d["id"] == removal:
                data["users"].remove(user_d)
                for index, u in enumerate(data["users"], start = 1):
                    u["id"] = index
                write_json(data)
                print("----------------------------")
                print("Пользователь успешно удален!")
                print("----------------------------")
                return
        else:
            print("Данного пользователя не существует!")
            continue

def  change_roles(user_found):
    while True:
        if not has_permission(user_found, "change_roles"):
            print("У вас нет прав на выполнение команды")
            return
        view_user()
        print("--------------------------------------")
        print("Введите id пользователя для смены роли")
        print("--------------------------------------")

        try:
            chois = int(input("input: "))

        except ValueError:
            print("Введите цифру!")
            continue

        if chois == 1:
            print("Нельзя снять роль с главного админа!")
            continue

        data = read_json()
        for user_d in data["users"]:
            if user_d["id"] == chois:
                print(user_d["id"], " - ", user_d["login"] )
                print("role - ", user_d["role"])
                print("-------------------")
                print("Введите новую роль!")
                print("-------------------")
                new_role = input("input: ")
                if new_role == "admin":
                    user_d["role"] = new_role
                    write_json(data)
                    print("Роль сохранена")
                    return
                elif new_role == "user":
                    user_d["role"] = new_role
                    write_json(data)
                    print("Роль сохранена")
                    return
                else:
                    print("Ввведите user/admin")
                    continue
        else:
            print("Данного пользователя не существует!")
            continue

def change_status(user_found):
    while True:
        if not has_permission(user_found, "change_status"):
            print("У вас нет прав на выполнение команды")
            return       
        print("Забанить или разбанить? (ban/unban)")
        select = input("input: ")
        
        data = read_json()
        
        if select == "ban":
            # Показать доступных пользователей (status == "available" и role != "admin")
            print("Доступные пользователи для бана:")
            available_users = [user for user in data["users"] if user["status"] == "available" and user["role"] != "admin"]
            if not available_users:
                print("Нет доступных пользователей для бана.")
                continue
            for user_d in available_users:
                print("--------------------------------")
                print("id - ", user_d["id"])
                print("name - ", user_d["login"])
                print("age - ", user_d["age"])
                print("status - ", user_d["status"])
                print("role - ", user_d["role"])
                print("--------------------------------")
            
            try:
                print("Введите id пользователя которого хотите забанить")
                choise = int(input("input: "))
            except ValueError:
                print("Введите цифру!")
                continue
            
            # Найти пользователя по ID
            user_to_ban = next((user for user in data["users"] if user["id"] == choise and user["status"] == "available" and user["role"] != "admin"), None)
            if user_to_ban:
                user_to_ban["status"] = "blocked"
                write_json(data)
                print("Пользователь забанен")
                break  # Выход из цикла
            else:
                print("Пользователь с таким ID не найден или уже забанен.")
        
        elif select == "unban":
            # Показать заблокированных пользователей
            print("Заблокированные пользователи для разбана:")
            blocked_users = [user for user in data["users"] if user["status"] == "blocked"]
            if not blocked_users:
                print("Нет заблокированных пользователей.")
                continue
            for user_d in blocked_users:
                print("--------------------------------")
                print("id - ", user_d["id"])
                print("name - ", user_d["login"])
                print("age - ", user_d["age"])
                print("status - ", user_d["status"])
                print("role - ", user_d["role"])
                print("--------------------------------")
            
            try:
                print("Введите id пользователя которого хотите разбанить")
                choise = int(input("input: "))
            except ValueError:
                print("Введите цифру!")
                continue
            
            # Найти пользователя по ID
            user_to_unban = next((user for user in data["users"] if user["id"] == choise and user["status"] == "blocked"), None)
            if user_to_unban:
                user_to_unban["status"] = "available"
                write_json(data)
                print("Пользователь разбанен")
                break  # Выход из цикла
            else:
                print("Пользователь с таким ID не найден или не забанен.")
        
        else:
            print("Введите ban/unban")
            continue

def autorization():
    print("------------------------------------------------------")
    print("Для входа в систему вам необходимо зарегестрироваться")
    print("------------------------------------------------------")
    print("Регистрация строго с 15 лет!!!")
    print("------------------------------------------------------")
    data = read_json()
    while True:
        if len(data["users"]) == 0:
            role = "admin"
        else:
            role = "user"

        status = "available"

        login = input("Введите логин: ")

        if len(login) < 4:
            print("Ваш логин слишком короткий")
            continue
                
        for task in data["users"]:
            if task["login"] == login:
                print("Данный логин уже занят")
                break
        else:
            password = input("Введите пароль: ") 
            repit = input("Повторите пароль: ")

            if password != repit:
                print("Пароли не совпадают")
                continue
            try:
                age = int(input("Введите ваш возраст: "))
                if age < 15:
                    print("Ваш возраст к сожалению слишком маленький!")
                    sys.exit()
            except ValueError:
                print("Введите цифру")
                  
            new_id = len(data["users"]) + 1

            users = {
            "id": new_id,
            "login": login,
            "age": age,
            "password": password,
            "role": role,
            "status": status
            }
            data["users"].append(users)
            write_json(data)

            print("Вы успешно зарегестрировались! ", "\n")
            break

def account_login():
    data = read_json()
    print("-----------------")
    print("Войдите в систему")
    print("-----------------")
    while True:
        login = input("Введите свой логин: ") 
        user_found = None
        for user in data["users"]:
            if user["login"] == login:
                user_found = user
                break
        if user_found is None:
            print("Логин не найден")
            continue
            
        if user_found["status"] != "available":
            print("-------------------------------------")
            print("Ваш аккаунт был заблокирован админом!")
            print("-------------------------------------")
            return

        password = input("Введите свой пароль: ")
        if user["password"] != password:
           print("Неверный пароль")
           continue
        else:
            print("Вы успешно вошли в систему")
            console_panel(user_found)
            break

def console_panel(user_found):
    while True:
            print("----------------------------")
            print("Доступные команды:")
            print("----------------------------")
            print("view profile (U)")
            print("view user (M/A)")
            print("change name (U)")
            print("change password (U)")
            print("delete user (A)")
            print("change roles (A)")
            print("change status (M/A)")
            print("exit")
            commands = input("Choise: ")
            if commands == "exit":
                return
            elif commands == "view profile":
                view_profile(user_found)
            elif commands == "view user":
                view_user(user_found) 
            elif commands == "change name":
                change_name(user_found)
            elif commands == "change password":
                change_password(user_found)
            elif commands == "delete user":
                delete_user(user_found)
            elif commands == "change roles":
                change_roles(user_found)
            elif commands == "change status":
                change_status(user_found)
            else:
                print("Введите существующую команду!")
                continue

def menu():
    while True:
        print("l - Вход")
        print("r - Регистрация")
        account = input("Choise: ")
        if account == "l":
            account_login()
            break
        elif account == "r":
            autorization()
            account_login()
            break
        else:
            print("Введите 'l' если у вас есть аккаунт или 'r' для создания аккаунта!")
            continue

menu()

