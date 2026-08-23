import pytest

from .solution import Library


def test_borrow_and_return_changes_availability() -> None:
    library = Library()
    library.add_book("Clean Code")
    library.add_book("Algorithms")
    library.borrow("Clean Code")
    assert library.available_titles() == ["Algorithms"]
    library.return_book("Clean Code")
    assert library.available_titles() == ["Algorithms", "Clean Code"]


def test_rejects_invalid_transitions() -> None:
    library = Library()
    library.add_book("Dune")
    with pytest.raises(ValueError):
        library.add_book("Dune")
    library.borrow("Dune")
    with pytest.raises(ValueError):
        library.borrow("Dune")
    library.return_book("Dune")
    with pytest.raises(ValueError):
        library.return_book("Dune")
