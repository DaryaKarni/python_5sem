# my_exceptions.py

class StudentManagementError(Exception):
    """Базовое исключение для пакета управления студентами"""
    pass

class StudentNotFoundError(StudentManagementError):
    """Студент не найден"""
    pass

class DuplicateStudentError(StudentManagementError):
    """Дубликат студента"""
    pass

class InvalidDataError(StudentManagementError):
    """Неверные данные"""
    pass

class CSVError(StudentManagementError):
    """Базовое исключение для ошибок CSV обработки"""
    pass

class CSVFileNotFoundError(CSVError):
    """Файл не найден"""
    pass

class CSVPermissionError(CSVError):
    """Ошибка прав доступа к файлу"""
    pass

class InvalidCSVFormatError(CSVError):
    """Некорректный формат CSV файла"""
    pass

class EmptyDataError(InvalidDataError):
    """Отсутствуют обязательные данные"""
    pass

class InvalidIDError(InvalidDataError):
    """Некорректный идентификатор студента"""
    pass

class DuplicateIDError(InvalidDataError):
    """Дубликат ID студента"""
    pass

class InvalidGradeError(InvalidDataError):
    """Некорректная оценка"""
    pass

class ExportError(CSVError):
    """Ошибка при экспорте данных"""
    pass
