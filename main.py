"""Точка входу: створює Model, View і Controller та запускає програму."""

from controller import TaskController
from model import TaskModel
from view import TaskView


def main() -> None:
    controller = TaskController(TaskModel(), TaskView())
    controller.run()


if __name__ == "__main__":
    main()
