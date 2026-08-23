import pytest

from .solution import word_frequency


def test_counts_case_insensitively() -> None:
    assert word_frequency("Python python PYTHON") == {"python": 3}


def test_splits_on_whitespace_only() -> None:
    assert word_frequency("hi, hi,\nthere") == {"hi,": 2, "there": 1}
    assert word_frequency("   ") == {}


def test_rejects_non_string() -> None:
    with pytest.raises(TypeError):
        word_frequency(["python"])  # type: ignore[arg-type]
