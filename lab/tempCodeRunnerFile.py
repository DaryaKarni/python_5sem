# main.py
import sys
from lab.io_utils import CSVHandler
from lab.processing import StudentService
from lab.models import Student
from lab.errors import *

def menu():
    service = StudentService()
    current_file = None

    while True:
        print("\n=== СИСТЕМА УПРАВЛЕНИЯ СТУДЕНТАМИ ===")
        print("1. Загрузка из CSV")
        print("2. Сохранение в CSV")
        print("3. Показать всех студентов")
        print("4. Добавить студента")
        print("5. Удалить по ID")
        print("6. Обновить оценки по ID")
        print("7. Показать статистику")
        print("8. Экспорт ТОП-N студентов")
        print("9. Сортировка студентов")
        print("0. Выход")

        choice = input("Выберите пункт: ").strip()

        try:
            if choice == "1":
                filename = input("Введите путь к CSV: ").strip()
                use_header = input("Файл содержит заголовок? (y/n): ").lower() == "y"
                students = CSVHandler.read_students(filename, use_header)
                service.clear()
                for s in students:
                    service.add_student(s)
                current_file = filename
                print(f"Загружено {len(students)} студентов")

            elif choice == "2":
                if not service.get_all():
                    print("Нет студентов для сохранения")
                    continue
                filename = input("Введите имя файла: ").strip()
                include_header = input("Включить заголовок? (y/n): ").lower() == "y"
                CSVHandler.write_students(filename, service.get_all(), include_header)
                print("Файл успешно сохранён")

            elif choice == "3":
                for s in service.get_all():
                    print(s)

            elif choice == "4":
                sid = int(input("ID: "))
                name = input("ФИО: ").strip()
                grades = []
                while True:
                    g = input("Оценка (Enter для выхода): ").strip()
                    if not g:
                        break
                    grades.append(int(g))
                service.add_student(Student(sid, name, grades))
                print("Студент добавлен")

            elif choice == "5":
                sid = int(input("ID студента: "))
                service.delete_student(sid)
                print("Студент удалён")

            elif choice == "6":
                sid = int(input("ID студента: "))
                grades = []
                while True:
                    g = input("Оценка (Enter для выхода): ").strip()
                    if not g:
                        break
                    grades.append(int(g))
                service.update_grades(sid, grades)
                print("Оценки обновлены")

            elif choice == "7":
                stats = service.statistics()
                print(stats)

            elif choice == "8":
                n = int(input("N = "))
                filename = input("Файл для экспорта: ").strip()
                top_students = service.get_top_n(n)
                CSVHandler.write_students(filename, top_students, include_header=True)
                print(f"Экспортировано {len(top_students)} студентов")

            elif choice == "9":
                key = input("Сортировать по (avg|name|id): ").strip()
                for s in service.sort_students(key):
                    print(s)

            elif choice == "0":
                print("Выход")
                sys.exit(0)

            else:
                print("Неверный выбор!")

        except Exception as e:
            print(f"Ошибка: {e}")


if __name__ == "__main__":
    menu()
