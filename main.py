import json
import os

FILE_NAME = "data_task.json"

NAME_PROG = """########################################
#                TODO                  #
########################################
"""

HELP_PRINT = """------------------------------------------------
Доступные команды для работы с TODO:
- add      : 'ваша задача'
- edit     : через запятую 'ID', 'Задача'
- get_all  : получить список всех задач
- todo     : изменить статус выполнения
- delete   : удалить задачу
- exit     : выйти из программы
------------------------------------------------
"""


def load_data():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as file:
        return json.load(file)


def save_data(tasks):
    with open(FILE_NAME, "w", encoding="utf-8") as file:
        json.dump(tasks, file, ensure_ascii=False, indent=4)


print(NAME_PROG)
print(HELP_PRINT)

data = load_data()
default_status = "[в процессе]"

while True:
    print("Введите команду: ")
    comand = input()

    #   Выйти из программы
    if comand == "exit":
        break

    #   Добавить задачу
    elif comand == "add":
        task_text = input("Введите задачу: ")
        data.append({"task": task_text, "status": default_status})
        save_data(data)
        print("Задача была добавлена!")

    #   Изменить задачу
    elif comand == "edit":
        try:
            task_id = int(input("Введите ID задачи"))
            if 0 <= task_id < len(data):
                new_text = input("Введите новую задачу: ")
                data[task_id] = new_text
                save_data(data)
                print("Задача обновлена!")
            else:
                print("Ошибка: задачи с таким ID нет!")
        except ValueError:
            print("Ошибка: ID должно быть числом!")

    #   Изменить статус задачи
    elif comand == "todo":
        try:
            todo_id = int(input("Введите ID задачи: "))
            if 0 <= todo_id < len(data):
                if data[todo_id]["status"] == "[в процессе]":
                    data[todo_id]["status"] = "[выполнена]"
                else:
                    data[todo_id]["status"] = "[в процессе]"
                save_data(data)
                print(f"Статус задачи изменен на '{data[todo_id]['status']}'")
            else:
                print("Ошибка: задачи с таким ID нет!")
        except ValueError:
            print("Ошибка: ID должен быть числом!")

    #   Получить все задачи
    elif comand == "get_all":
        if not data:
            print("Список задач пуст.")
        for task_id, item in enumerate(data):
            print(f"ID: {task_id} | {item['status']} {item['task']}")

    #   Удаление задачи
    elif comand == "delete":
        try:
            delete_id = int(input("Введите ID задачи: "))
            if 0 <= delete_id < len(data):
                data.pop(delete_id)
                save_data(data)
                print("Задача удалена!")
            else:
                print("Ошибка: задачи с таким ID нет!")
        except ValueError:
            print("Ошибка: ID должен быть числом!")

    else:
        print("Неизвестная команда. Попробуйте снова.")
