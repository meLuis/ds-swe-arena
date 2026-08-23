from .solution import selection_sort


def test_sorts_values() -> None:
    assert selection_sort([3, 1, 2]) == [1, 2, 3]
    assert selection_sort([2, -1, 2, 0]) == [-1, 0, 2, 2]


def test_preserves_input() -> None:
    values = [3, 1]
    assert selection_sort(values) == [1, 3]
    assert values == [3, 1]


def test_handles_empty() -> None:
    assert selection_sort([]) == []
