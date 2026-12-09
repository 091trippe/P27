"""Model: зберігає завдання та виконує операції з ними. Нічого не виводить."""


class Task:
    """Одне завдання: назва і стан виконання."""

    def __init__(self, title: str):
        self.title = title
        self.done = False


class TaskModel:
    """Список завдань і операції над ним."""

    def __init__(self):
        self._tasks: list[Task] = []

    def add_task(self, title: str) -> Task:
        title = title.strip()
        if not title:
            raise ValueError("назва завдання не може бути порожньою")
        task = Task(title)
        self._tasks.append(task)
        return task

    def get_tasks(self) -> list[Task]:
        return list(self._tasks)

    def mark_done(self, number: int) -> Task:
        task = self._tasks[self._to_index(number)]
        task.done = True
        return task

    def delete_task(self, number: int) -> Task:
        return self._tasks.pop(self._to_index(number))

    def _to_index(self, number: int) -> int:
        """Перетворює номер завдання (з 1) на індекс списку з перевіркою меж."""
        if not 1 <= number <= len(self._tasks):
            raise IndexError(f"завдання з номером {number} не існує")
        return number - 1
