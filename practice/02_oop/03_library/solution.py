"""Library loans."""


class Library:
    def __init__(self) -> None:
        raise NotImplementedError

    def add_book(self, title: str) -> None:
        raise NotImplementedError

    def borrow(self, title: str) -> None:
        raise NotImplementedError

    def return_book(self, title: str) -> None:
        raise NotImplementedError

    def available_titles(self) -> list[str]:
        raise NotImplementedError
