NAME_PROG = """########################################
#                TODO                  #
########################################
"""

HELP_PRINT = """------------------------------------------------
Доступные команды для работы с TODO:
- add 'ваша задача'
- edit через запятую 'ID', 'Задача'
- get_all получить список всех задач
- todo 'ID'
- exit выйти из программы
------------------------------------------------
"""

print(NAME_PROG)
print(HELP_PRINT)

data = [["task-1", "[в процессе]"], ["task-2", "[в процессе]"]]
data_todo = "[в процессе]"

while True:
    print("Введите команду: ")
    comand = input()

    #   Выйти из программы
    if comand == "exit":
        break

    #   Добавить задачу
    if comand == "add":
        print("Введите задачу: ")
        data.append([input(), data_todo])
        print("Задача была добавлена!")

    #   Изменить задачу
    if comand == "edit":
        try:
            print("Введите ID задачи")
            id = int(input())
            print("Введите новую задачу: ")
            edit_task = [input(), data_todo]
            data[id] = edit_task
        except ValueError:
            print("++++++++++++++++++++++++++++++++++++")
            print("Ошибка: ID должно быть числом!")
            print("Попробуйте снова!")
            print("++++++++++++++++++++++++++++++++++++")

    #   Изменить статус задачи
    if comand == "todo":
        print("Введите ID задачи:")
        todo_id = int(input())

        if data[todo_id][1] == "[в процессе]":
            data[todo_id][1] = "[выполнена]"
            print("Статус здачи изменен как '[выполнена]'")
        else:
            data[todo_id][1] = "[в процессе]"
            print("Статус здачи изменен как '[в процессе]'")



    #   Получить все задачи
    if comand == "get_all":
        id = 0
        for n in data:
            print(f"ID: {id}: {n}")
            id += 1

    #   Удаление задачи
    if comand == "delete":
        print("Введите ID задачи:")
        delete_id = int(input())
        data.pop(delete_id)
        print("Задача удалена!")
