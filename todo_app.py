# Домашнее задание: Управление задачами

# Создаем три пустых списка
today = []
tomorrow = []
other = []

print("Добро пожаловать в планировщик задач!")
print("Доступные команды: add, show, exit")

while True:
    # Запрашиваем команду
    command = input("\nВведите команду: ").strip().lower()

    # Команда добавления задачи
    if command == "add":
        date = input("Введите дату: ").strip()
        task = input("Введите задачу: ")

        # Добавляем задачу в нужный список
        if date.lower() == "сегодня":
            today.append(task)
            print(f"Задача '{task}' добавлена в список 'Сегодня'")
        elif date.lower() == "завтра":
            tomorrow.append(task)
            print(f"Задача '{task}' добавлена в список 'Завтра'")
        else:
            other.append(task)
            print(f"Задача '{task}' добавлена в список 'Другие'")

    # Команда показа всех задач
    elif command == "show":
        print("\n--- Ваши задачи ---")
        print("Сегодня:")
        print(today)
        print("\nЗавтра:")
        print(tomorrow)
        print("\nДругие:")
        print(other)

    # Команда выхода
    elif command == "exit":
        print("\nСпасибо за использование! До свидания!")
        break  # Завершаем цикл и программу

    # Неизвестная команда
    else:
        print("Неизвестная команда. Используйте: add, show, exit")
