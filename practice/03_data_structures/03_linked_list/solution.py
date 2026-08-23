"""Singly linked list."""


class LinkedList:
    def __init__(self) -> None:
        raise NotImplementedError

    def append(self, value: object) -> None:
        raise NotImplementedError

    def prepend(self, value: object) -> None:
        raise NotImplementedError

    def remove_first(self, value: object) -> bool:
        raise NotImplementedError

    def to_list(self) -> list[object]:
        raise NotImplementedError

    def size(self) -> int:
        raise NotImplementedError
