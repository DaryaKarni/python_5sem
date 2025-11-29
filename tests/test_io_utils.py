import os
import tempfile
import pytest
from lab.io_utils import CSVHandler
from lab.models import Student
from lab.errors import InvalidCSVFormatError, InvalidGradeError, InvalidIDError


def test_read_students_with_header(tmp_path):
    csv_content = "id,name,grade1,grade2\n1,Test User,90,80\n2,Another,70,60"
    file = tmp_path / "students.csv"
    file.write_text(csv_content, encoding="utf-8")

    students = CSVHandler.read_students(str(file), has_header=True)
    assert len(students) == 2
    assert students[0].name == "Test User"
    assert students[0].grades == [90, 80]


def test_invalid_id_raises(tmp_path):
    csv_content = "id,name,grade1\nabc,User,90"
    file = tmp_path / "invalid.csv"
    file.write_text(csv_content, encoding="utf-8")

    students = CSVHandler.read_students(str(file), has_header=True)
    assert len(students) == 0



def test_write_and_read_roundtrip(tmp_path):
    students = [
        Student(1, "Ivanov", [90, 80]),
        Student(2, "Petrova", [100]),
    ]
    filename = tmp_path / "roundtrip.csv"
    CSVHandler.write_students(str(filename), students, include_header=True)
    read_back = CSVHandler.read_students(str(filename), has_header=True)
    assert len(read_back) == len(students)
    assert read_back[0].name == "Ivanov"
