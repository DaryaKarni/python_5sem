# student_service.py
from typing import List
from lab.models import Student
from lab.errors import StudentNotFoundError, InvalidDataError, DuplicateIDError


class StudentService:
    def __init__(self):
        self.students: List[Student] = []

    def add_student(self, student: Student) -> None:
        if any(s.id == student.id for s in self.students):
            raise DuplicateIDError(f"Студент с ID {student.id} уже существует")
        self.students.append(student)

    def get_student(self, student_id: int) -> Student:
        for s in self.students:
            if s.id == student_id:
                return s
        raise StudentNotFoundError(f"Студент с ID {student_id} не найден")

    def delete_student(self, student_id: int) -> None:
        student = self.get_student(student_id)
        self.students.remove(student)

    def update_grades(self, student_id: int, new_grades: List[int]) -> None:
        student = self.get_student(student_id)
        for g in new_grades:
            if not isinstance(g, int) or g < 0 or g > 100:
                raise InvalidDataError(f"Некорректная оценка: {g}")
        student.grades = new_grades

    def clear(self) -> None:
        self.students.clear()

    # Queries
    def get_all(self) -> List[Student]:
        return list(self.students)

    def sort_students(self, key: str = 'avg', reverse: bool = False) -> List[Student]:
        if key == 'avg':
            return sorted(self.students, key=lambda s: s.average, reverse=reverse)
        if key == 'name':
            return sorted(self.students, key=lambda s: s.name.lower(), reverse=reverse)
        if key == 'id':
            return sorted(self.students, key=lambda s: s.id, reverse=reverse)
        raise InvalidDataError(f"Неизвестный ключ сортировки: {key}")

    def filter_by_name(self, substring: str) -> List[Student]:
        q = substring.strip().lower()
        return [s for s in self.students if q in s.name.lower()]

    def get_top_n(self, n: int) -> List[Student]:
        if n <= 0:
            raise InvalidDataError("N должен быть положительным")
        return sorted(self.students, key=lambda s: s.average, reverse=True)[:n]

    def statistics(self) -> dict:
        total = len(self.students)
        if total == 0:
            return {
                'total_students': 0,
                'overall_average': 0.0,
                'best_student': None,
                'worst_student': None,
            }
        overall_avg = sum(s.average for s in self.students) / total
        best = max(self.students, key=lambda s: s.average)
        worst = min(self.students, key=lambda s: s.average)
        return {
            'total_students': total,
            'overall_average': overall_avg,
            'best_student': {'id': best.id, 'name': best.name, 'average': best.average},
            'worst_student': {'id': worst.id, 'name': worst.name, 'average': worst.average},
        }
