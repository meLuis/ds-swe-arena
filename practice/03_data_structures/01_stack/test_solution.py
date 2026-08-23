import pytest

from .solution import Stack


def test_uses_lifo_order() -> None:
    stack = Stack()
    stack.push("a")
    stack.push("b")
    assert stack.peek() == "b"
    assert stack.pop() == "b"
    assert stack.pop() == "a"


def test_reports_state() -> None:
    stack = Stack()
    assert stack.is_empty() is True
    stack.push(1)
    assert stack.size() == 1
    assert stack.is_empty() is False


@pytest.mark.parametrize("method", ["pop", "peek"])
def test_rejects_empty_operation(method: str) -> None:
    with pytest.raises(IndexError):
        getattr(Stack(), method)()
