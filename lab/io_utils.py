# csv_handler.py

import csv
import os
from typing import List, Optional
from lab.models import Student
from lab.errors import (
    CSVFileNotFoundError,
    CSVPermissionError,
    InvalidCSVFormatError,
    InvalidIDError,
    EmptyDataError,
    InvalidGradeError,
    DuplicateIDError,
    ExportError,
)


class CSVHandler:
    @staticmethod
    def read_students(filename: str, has_header: bool = True) -> List[Student]:
        """
        Чтение студентов из CSV файла.

        Args:
            filename (str): путь к файлу
            has_header (bool): True, если есть заголовок; False, если нет

        Returns:
            List[Student]: список студентов
        """
        if not os.path.exists(filename):
            raise CSVFileNotFoundError(f"Файл не найден: {filename}")

        students: List[Student] = []
        seen_ids = set()

        try:
            with open(filename, mode="r", encoding="utf-8", newline="") as f:
                reader = csv.reader(f)

                header: Optional[List[str]] = None
                if has_header:
                    header = next(reader, None)
                    if not header:
                        raise InvalidCSVFormatError("CSV файл пустой")

                line_num = 1 if has_header else 0
                for row in reader:
                    line_num += 1
                    if not row or all(col.strip() == "" for col in row):
                        continue  # пропускаем пустые строки

                    try:
                        student = CSVHandler._parse_student_row(row)
                        if student.id in seen_ids:
                            raise DuplicateIDError(f"Дубликат ID {student.id} (строка {line_num})")
                        seen_ids.add(student.id)
                        students.append(student)
                    except (InvalidIDError, EmptyDataError, InvalidGradeError, DuplicateIDError) as e:
                        print(f"⚠️ Предупреждение: строка {line_num} пропущена - {e}")

        except PermissionError:
            raise CSVPermissionError(f"Нет доступа к файлу: {filename}")
        except csv.Error as e:
            raise InvalidCSVFormatError(f"Ошибка формата CSV: {e}")

        return students

    @staticmethod
    def _parse_student_row(row: List[str]) -> Student:
        """Преобразует строку CSV в объект Student"""

        # ID
        try:
            student_id = int(row[0])
            if student_id <= 0:
                raise InvalidIDError("ID должен быть положительным")
        except ValueError:
            raise InvalidIDError(f"Некорректный ID: {row[0]}")

        # Имя
        if len(row) < 2 or not row[1].strip():
            raise EmptyDataError("Имя не может быть пустым")
        name = row[1].strip()

        # Оценки
        grades: List[int] = []
        for i in range(2, len(row)):
            grade_str = row[i].strip()
            if grade_str:  # пустые ячейки пропускаем
                try:
                    grade = int(grade_str)
                    if grade < 0 or grade > 100:
                        raise InvalidGradeError(f"Оценка {grade} вне диапазона 0–100")
                    grades.append(grade)
                except ValueError:
                    raise InvalidGradeError(f"Некорректная оценка: {grade_str}")

        return Student(student_id, name, grades)

    @staticmethod
    def write_students(filename: str, students: List[Student], include_header: bool = True) -> None:
        """
        Запись студентов в CSV файл.

        Args:
            filename (str): путь к файлу
            students (List[Student]): список студентов
            include_header (bool): записывать ли заголовок
        """
        try:
            if not students:
                raise ExportError("Нет данных для экспорта")

            # Определяем максимальное количество оценок
            max_grades = max(len(s.grades) for s in students)

            with open(filename, mode="w", encoding="utf-8", newline="") as f:
                writer = csv.writer(f)

                if include_header:
                    header = ["id", "name"] + [f"grade{i+1}" for i in range(max_grades)]
                    writer.writerow(header)

                for s in students:
                    row = [s.id, s.name] + s.grades + [""] * (max_grades - len(s.grades))
                    writer.writerow(row)

        except PermissionError:
            raise CSVPermissionError(f"Нет доступа к файлу: {filename}")
        except OSError as e:
            raise ExportError(f"Ошибка при записи: {e}")
