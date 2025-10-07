import datetime
from colorama import init, Fore, Style

init(autoreset=True)

class ToDo:
    def __init__(self, filename='tasks.txt'):
        self.filename = filename
        self.tasks = self.load_tasks()

    def load_tasks(self):
        tasks = []
        try:
            with open(self.filename, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if not line:
                        continue
                    date_str, description = line.split(';', 1)
                    due_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()
                    tasks.append({'date': due_date, 'desc': description})
        except FileNotFoundError:
            pass
        return tasks

    def save_task(self, due_date, description):
        with open(self.filename, 'a', encoding='utf-8') as f:
            f.write(f"{due_date.strftime('%Y-%m-%d')};{description}\n")
        self.tasks.append({'date': due_date, 'desc': description})

    def display_tasks(self):
        today = datetime.date.today()
        if not self.tasks:
            print("Задачи отсутствуют.")
            return
        for task in self.tasks:
            if task['date'] < today:
                color = Fore.RED
            elif task['date'] == today:
                color = Fore.YELLOW
            else:
                color = Fore.GREEN1
            print(f"{color}{task['date']} - {task['desc']}")

    def add_task(self):
        date_input = input("Введите дату задачи (ГГГГ-ММ-ДД): ")
        try:
            due_date = datetime.datetime.strptime(date_input, '%Y-%m-%d').date()
        except ValueError:
            print("Неверный формат даты.")
            return
        description = input("Описание задачи: ")
        self.save_task(due_date, description)
        print("Задача добавлена.")

def main():
    todo = ToDo()

    while True:
        print("\n1. Показать задачи")
        print("2. Добавить задачу")
        print("3. Выйти")
        choice = input("Выберите действие: ")

        if choice == '1':
            todo.display_tasks()
        elif choice == '2':
            todo.add_task()
        elif choice == '3':
            break
        else:
            print("Некорректный выбор.")

if __name__ == '__main__':
    main()