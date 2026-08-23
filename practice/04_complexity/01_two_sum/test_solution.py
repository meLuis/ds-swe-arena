from .solution import two_sum


def test_finds_pair() -> None:
    assert two_sum([2, 7, 11, 15], 9) == (0, 1)
    assert two_sum([5, 1, 4], 9) == (0, 2)


def test_uses_distinct_indices_for_duplicates() -> None:
    assert two_sum([3, 3], 6) == (0, 1)


def test_returns_none_when_absent() -> None:
    assert two_sum([1, 2, 3], 100) is None
