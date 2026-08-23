from .solution import merge_sorted


def test_merges_interleaved_lists() -> None:
    assert merge_sorted([1, 4, 8], [2, 3, 9]) == [1, 2, 3, 4, 8, 9]


def test_handles_empty_and_duplicates() -> None:
    assert merge_sorted([], [1, 2]) == [1, 2]
    assert merge_sorted([1, 2], [2, 3]) == [1, 2, 2, 3]


def test_preserves_inputs() -> None:
    left = [1, 3]
    right = [2, 4]
    merge_sorted(left, right)
    assert left == [1, 3]
    assert right == [2, 4]
