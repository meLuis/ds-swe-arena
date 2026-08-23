import pytest

from .solution import Queue


def test_uses_fifo_order() -> None:
    queue = Queue()
    queue.enqueue("a")
    queue.enqueue("b")
    assert queue.front() == "a"
    assert queue.dequeue() == "a"
    assert queue.dequeue() == "b"


def test_reports_state() -> None:
    queue = Queue()
    assert queue.is_empty() is True
    queue.enqueue(1)
    assert queue.size() == 1


@pytest.mark.parametrize("method", ["dequeue", "front"])
def test_rejects_empty_operation(method: str) -> None:
    with pytest.raises(IndexError):
        getattr(Queue(), method)()
