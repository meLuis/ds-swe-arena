"""Task board."""


class TaskBoard:
    def __init__(self) -> None:
        raise NotImplementedError

    def add(self, title: str) -> int:
        raise NotImplementedError

    def complete(self, task_id: int) -> None:
        raise NotImplementedError

    def pending_titles(self) -> list[str]:
        raise NotImplementedError
