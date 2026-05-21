def get_average(students: list[dict]) -> float | None:
    """
    Retorna la nota media de todos los alumnos.
    """
    if not students:
        return None
    
    grades = [student.get("grade") for student in students]

    return sum(grades) / len(students)


def get_passed(students: list[dict]) -> list[str]:
    """
    Retorna una lista con los nombres de los alumnos que han aprobado.
    """
    
    return [student.get("name") for student in students if student.get("grade") >= 5]


def get_top_student(students: list[dict]) -> str | None:
    """
    Retorna el nombre del alumno con la nota más alta.
    """
    if not students:
        return None
    
    return max(students, key=lambda student: student.get("grade"))["name"]


if __name__ == "__main__":
    students = [
        {"name": "Ana", "grade": 8.5},
        {"name": "Luis", "grade": 4.0},
        {"name": "Marta", "grade": 9.2},
        {"name": "Pedro", "grade": 6.0},
        {"name": "Sara", "grade": 4.8},
    ]

    print(get_average(students))
    print(get_passed(students))
    print(get_top_student(students))
