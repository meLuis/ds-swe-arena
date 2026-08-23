import pytest

from .solution import normalize_title


def test_normalizes_whitespace_and_case() -> None:
    assert normalize_title("  hello   world  ") == "Hello World"
    assert normalize_title("python\tfor\nengineers") == "Python For Engineers"


def test_accepts_empty_text() -> None:
    assert normalize_title("") == ""


def test_rejects_non_string() -> None:
    with pytest.raises(TypeError):
        normalize_title(42)  # type: ignore[arg-type]
