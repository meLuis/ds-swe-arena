"""LIFO stack."""


class Stack:
    def __init__(self) -> None:
        raise NotImplementedError

    def push(self, value: object) -> None:
        raise NotImplementedError

    def pop(self) -> object:
        raise NotImplementedError

    def peek(self) -> object:
        raise NotImplementedError

    def is_empty(self) -> bool:
        raise NotImplementedError

    def size(self) -> int:
        raise NotImplementedError
