from .solution import unique_in_order


def test_preserves_first_occurrence_order() -> None:
    assert unique_in_order([3, 1, 3, 2, 1]) == [3, 1, 2]


def test_preserves_input() -> None:
    values = ["a", "a", "b"]
    assert unique_in_order(values) == ["a", "b"]
    assert values == ["a", "a", "b"]


def test_handles_empty_input() -> None:
    assert unique_in_order([]) == []
