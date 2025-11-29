import pytest
from lab.processing import StudentService
from lab.models import Student
from lab.errors import DuplicateIDError, StudentNotFoundError


def setup_service():
    s = StudentService()
    s.add_student(Student(1, "Ivanov", [80, 90]))
    s.add_student(Student(2, "Petrova", [100, 90, 95]))
    return s


def test_add_duplicate():
    s = setup_service()
    with pytest.raises(DuplicateIDError):
        s.add_student(Student(1, "Other", [50]))


def test_delete_student():
    s = setup_service()
    s.delete_student(1)
    assert len(s.get_all()) == 1
    with pytest.raises(StudentNotFoundError):
        s.delete_student(999)


def test_sorting_and_filter():
    s = setup_service()
    sorted_by_avg = s.sort_students("avg", reverse=True)
    assert sorted_by_avg[0].name == "Petrova"

    filtered = s.filter_by_name("Ivan")
    assert len(filtered) == 1
    assert filtered[0].name == "Ivanov"


def test_statistics():
    s = setup_service()
    stats = s.statistics()
    assert stats["total_students"] == 2
    assert round(stats["overall_average"], 2) > 80
