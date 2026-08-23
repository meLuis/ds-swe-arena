import pytest

from .solution import TaskBoard


def test_adds_and_completes_in_order() -> None:
    board = TaskBoard()
    first = board.add("Study")
    second = board.add("Write notes")
    board.complete(first)
    assert (first, second) == (1, 2)
    assert board.pending_titles() == ["Write notes"]


def test_validates_title_and_identifier() -> None:
    board = TaskBoard()
    with pytest.raises(ValueError):
        board.add("")
    with pytest.raises(KeyError):
        board.complete(1)
