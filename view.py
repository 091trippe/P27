"""View: показує меню, список завдань і повідомлення. Без бізнес-логіки."""

from model import Task


class TaskView:

    def show_menu(self) -> None:
        print()
        print("1. Додати завдання")
        print("2. Показати всі")
        print("3. Позначити виконаним")
        print("4. Видалити")
        print("0. Вихід")

    def ask(self, prompt: str) -> str:
        return input(prompt)

    @staticmethod
    def format_task(task: Task) -> str:
        mark = "✓" if task.done else " "
        return f"[{mark}] {task.title}"

    def show_tasks(self, tasks: list[Task]) -> None:
        if not tasks:
            print("Список порожній.")
            return
        print("Список:")
        for number, task in enumerate(tasks, start=1):
            print(f"  {number}. {self.format_task(task)}")

    def show_added(self, task: Task) -> None:
        print(f"Додано: {task.title}")

    def show_status_changed(self, task: Task) -> None:
        print(f"Статус змінено: {self.format_task(task)}")

    def show_deleted(self, task: Task) -> None:
        print(f"Видалено: {task.title}")

    def show_error(self, message: str) -> None:
        print(f"Помилка: {message}")

    def show_goodbye(self) -> None:
        print("Роботу завершено.")
