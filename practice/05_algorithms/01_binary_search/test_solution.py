from .solution import binary_search


def test_finds_edges_and_middle() -> None:
    values = [1, 3, 5, 7, 9]
    assert binary_search(values, 1) == 0
    assert binary_search(values, 5) == 2
    assert binary_search(values, 9) == 4


def test_handles_missing_and_empty() -> None:
    assert binary_search([1, 3, 5], 4) is None
    assert binary_search([], 1) is None


def test_accepts_any_matching_duplicate_index() -> None:
    values = [1, 2, 2, 2, 3]
    result = binary_search(values, 2)
    assert result is not None
    assert values[result] == 2
