"""FIFO queue."""


class Queue:
    def __init__(self) -> None:
        raise NotImplementedError

    def enqueue(self, value: object) -> None:
        raise NotImplementedError

    def dequeue(self) -> object:
        raise NotImplementedError

    def front(self) -> object:
        raise NotImplementedError

    def is_empty(self) -> bool:
        raise NotImplementedError

    def size(self) -> int:
        raise NotImplementedError
