"""Student records."""


def passing_students(
    records: list[dict[str, object]], minimum_grade: float
) -> list[str]:
    passing_students_list = []
    for student in records:
        if "name" not in student or "grade" not in student:
            raise ValueError("Falta de claves")
        if not isinstance(student["grade"], (int, float)):
            raise TypeError("Nota no numérica")
        if student["grade"] >= minimum_grade:
            passing_students_list.append(student["name"])

    return passing_students_list
