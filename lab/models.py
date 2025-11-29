# student.py
from typing import List


class Student:
    def __init__(self, student_id: int, name: str, grades: List[int] = None):
        self.id = student_id
        self.name = name
        self.grades = grades if grades is not None else []

    @property
    def average(self) -> float:
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def __repr__(self):
        return f"Student(id={self.id}, name='{self.name}', grades={self.grades}, avg={self.average:.2f})"
