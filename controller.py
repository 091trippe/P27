"""Controller: приймає команди користувача і координує Model та View."""

from model import TaskModel
from view import TaskView


class TaskController:

    def __init__(self, model: TaskModel, view: TaskView):
        self.model = model
        self.view = view
        self.commands = {
            "1": self.add_task,
            "2": self.show_tasks,
            "3": self.mark_done,
            "4": self.delete_task,
        }

    def run(self) -> None:
        while True:
            self.view.show_menu()
            try:
                choice = self.view.ask("Ваш вибір: ").strip()
            except EOFError:  # введення закінчилося (наприклад, файл)
                choice = "0"
            if choice == "0":
                self.view.show_goodbye()
                break
            action = self.commands.get(choice)
            if action is None:
                self.view.show_error("невідома команда, введіть число від 0 до 4")
                continue
            try:
                action()
            except (ValueError, IndexError) as error:
                self.view.show_error(str(error))

    def add_task(self) -> None:
        title = self.view.ask("Назва завдання: ")
        task = self.model.add_task(title)
        self.view.show_added(task)

    def show_tasks(self) -> None:
        self.view.show_tasks(self.model.get_tasks())

    def mark_done(self) -> None:
        number = self._ask_number()
        task = self.model.mark_done(number)
        self.view.show_status_changed(task)

    def delete_task(self) -> None:
        number = self._ask_number()
        task = self.model.delete_task(number)
        self.view.show_deleted(task)

    def _ask_number(self) -> int:
        if not self.model.get_tasks():
            raise ValueError("список завдань порожній")
        text = self.view.ask("Номер завдання: ").strip()
        if not text.isdigit():
            raise ValueError(f"«{text}» не є номером завдання")
        return int(text)
