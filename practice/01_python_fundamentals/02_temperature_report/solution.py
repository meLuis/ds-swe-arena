"""Temperature report."""


def temperature_report(values: list[float], unit: str) -> dict[str, float | int | str]:
    if not all(isinstance(value, (int, float)) for value in values):
        raise TypeError("Invalid values. Please use numbers.")
    else:
        values = [float(value) for value in values]
    unit = unit.lower()
    if unit != "c" and unit != "f":
        raise ValueError("Invalid unit. Please use 'C' or 'F'.")
    else:
        if unit == "c":
            return {
                "unit": unit,
                "count": len(values),
                "minimum_celsius": min(values),
                "maximum_celsius": max(values),
                "average_celsius": sum(values) / len(values),
            }
        else:
            return {
                "unit": unit,
                "count": len(values),
                "minimum_celsius": (min(values) - 32) * 5 / 9,
                "maximum_celsius": (max(values) - 32) * 5 / 9,
                "average_celsius": (sum(values) / len(values) - 32) * 5 / 9,
            }
