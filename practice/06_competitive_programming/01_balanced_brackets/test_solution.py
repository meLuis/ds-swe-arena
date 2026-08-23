from .solution import is_balanced


def test_accepts_balanced_nested_brackets() -> None:
    assert is_balanced("a{b[c(d)e]f}") is True


def test_rejects_wrong_nesting_and_unmatched_brackets() -> None:
    assert is_balanced("([)]") is False
    assert is_balanced("(()") is False
    assert is_balanced("())") is False


def test_ignores_other_characters() -> None:
    assert is_balanced("Python 3.13!") is True
