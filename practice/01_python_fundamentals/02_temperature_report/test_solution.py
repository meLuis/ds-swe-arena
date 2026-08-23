import pytest

from .solution import temperature_report


def test_reports_celsius_values() -> None:
    assert temperature_report([0, 10, 20], "C") == {
        "unit": "c",
        "count": 3,
        "minimum_celsius": 0.0,
        "maximum_celsius": 20.0,
        "average_celsius": 10.0,
    }


def test_converts_fahrenheit_without_mutating_input() -> None:
    values = [32, 50, 68]
    assert temperature_report(values, "f")["average_celsius"] == 10.0
    assert values == [32, 50, 68]


@pytest.mark.parametrize(
    "values,unit,error",
    [([], "c", ValueError), ([1], "k", ValueError), (["hot"], "c", TypeError)],
)
def test_validates_input(
    values: list[float], unit: str, error: type[Exception]
) -> None:
    with pytest.raises(error):
        temperature_report(values, unit)
