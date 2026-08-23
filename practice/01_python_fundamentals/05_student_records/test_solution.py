import pytest

from .solution import passing_students


def test_filters_in_original_order_without_mutation() -> None:
    records = [
        {"name": "Ana", "grade": 15},
        {"name": "Luis", "grade": 10},
        {"name": "Mia", "grade": 15.5},
    ]
    assert passing_students(records, 15) == ["Ana", "Mia"]
    assert records[0] == {"name": "Ana", "grade": 15}


def test_validates_records() -> None:
    with pytest.raises(ValueError):
        passing_students([{"name": "Ana"}], 10)
    with pytest.raises(TypeError):
        passing_students([{"name": "Ana", "grade": "A"}], 10)
