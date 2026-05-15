# Учебный трекер курса — проект по основам объектного мышления


# Статусы домашнего задания
STATUS_NOT_SUBMITTED = "Not submitted"
STATUS_SUBMITTED = "Submitted"
STATUS_IN_REVIEW = "In review"
STATUS_NEEDS_REVISION = "Needs revision"
STATUS_ACCEPTED = "Accepted"


class Homework:
    """Домашнее задание к уроку."""

    def __init__(self, title, description):
        self.title = title
        self.description = description
        self.status = STATUS_NOT_SUBMITTED
        self.grade = None
        self.feedback = ""
        self.attempts = 0

    def submit(self):
        """Сдать домашнее задание."""
        self.status = STATUS_SUBMITTED
        self.attempts += 1

    def resubmit(self):
        """Повторно сдать домашнее задание после доработки."""
        if self.status != STATUS_NEEDS_REVISION:
            print(f"  Нельзя пересдать «{self.title}»: задание не отправлено на доработку.")
            return
        self.status = STATUS_SUBMITTED
        self.attempts += 1

    def start_review(self):
        """Перевести задание в статус проверки."""
        if self.status != STATUS_SUBMITTED:
            print(f"  Нельзя начать проверку «{self.title}»: задание не сдано.")
            return
        self.status = STATUS_IN_REVIEW

    def accept(self, grade, feedback):
        """Принять домашнее задание, поставить оценку и добавить обратную связь."""
        if self.status != STATUS_IN_REVIEW:
            print(
                f"  Нельзя принять «{self.title}»: задание не на проверке "
                f"(текущий статус: {self.status})."
            )
            return False
        if not isinstance(grade, int) or grade < 0 or grade > 10:
            print(
                f"  Нельзя принять «{self.title}»: оценка должна быть "
                f"целым числом от 0 до 10."
            )
            return False
        self.status = STATUS_ACCEPTED
        self.grade = grade
        self.feedback = feedback
        return True

    def send_for_revision(self, feedback):
        """Отправить домашнее задание на доработку."""
        if self.status != STATUS_IN_REVIEW:
            print(
                f"  Нельзя отправить «{self.title}» на доработку: задание не на проверке "
                f"(текущий статус: {self.status})."
            )
            return False
        self.status = STATUS_NEEDS_REVISION
        self.feedback = feedback
        self.grade = None
        return True

    def add_feedback(self, feedback):
        """Добавить комментарий преподавателя."""
        self.feedback = feedback

    def display_info(self):
        """Показать информацию о домашнем задании."""
        grade_text = self.grade if self.grade is not None else "нет"
        print(f"    Домашнее задание: {self.title}")
        print(f"      Описание: {self.description}")
        print(f"      Статус: {self.status}")
        print(f"      Попыток сдачи: {self.attempts}")
        print(f"      Оценка: {grade_text}")
        if self.feedback:
            print(f"      Комментарий: {self.feedback}")


class Lesson:
    """Отдельный урок курса."""

    def __init__(self, title, topic, duration_minutes):
        self.title = title
        self.topic = topic
        self.duration_minutes = duration_minutes
        self.homework = None

    def add_homework(self, homework):
        """Добавить домашнее задание к уроку."""
        self.homework = homework

    def display_info(self):
        """Показать информацию об уроке."""
        print(f"  Урок: {self.title}")
        print(f"    Тема: {self.topic}")
        print(f"    Длительность: {self.duration_minutes} мин.")
        if self.homework:
            self.homework.display_info()
        else:
            print("    Домашнее задание: не задано")


class Student:
    """Студент курса."""

    def __init__(self, name, email):
        self.name = name
        self.email = email
        self.completed_lessons = []
        self.submitted_homeworks = []

    def display_info(self):
        """Показать информацию о студенте."""
        print(f"Студент: {self.name} ({self.email})")

    def complete_lesson(self, lesson):
        """Отметить урок как пройденный."""
        if lesson not in self.completed_lessons:
            self.completed_lessons.append(lesson)
            print(f"  Студент {self.name} прошёл урок «{lesson.title}».")
        else:
            print(f"  Урок «{lesson.title}» уже отмечен как пройденный.")

    def submit_homework(self, homework):
        """Сдать домашнее задание."""
        if homework.status not in (STATUS_NOT_SUBMITTED,):
            print(f"  «{homework.title}» уже сдано или находится в другом статусе.")
            return
        homework.submit()
        if homework not in self.submitted_homeworks:
            self.submitted_homeworks.append(homework)
        print(f"  Студент {self.name} сдал домашнее задание «{homework.title}».")

    def resubmit_homework(self, homework):
        """Повторно сдать домашнее задание после доработки."""
        homework.resubmit()
        if homework.status == STATUS_SUBMITTED:
            if homework not in self.submitted_homeworks:
                self.submitted_homeworks.append(homework)
            print(f"  Студент {self.name} повторно сдал «{homework.title}».")

    def show_completed_lessons(self):
        """Показать список пройденных уроков."""
        print(f"  Пройденные уроки студента {self.name}:")
        if not self.completed_lessons:
            print("    (пока нет)")
            return
        for lesson in self.completed_lessons:
            print(f"    - {lesson.title}")

    def show_submitted_homeworks(self):
        """Показать список отправленных домашних заданий."""
        print(f"  Сданные домашние задания студента {self.name}:")
        if not self.submitted_homeworks:
            print("    (пока нет)")
            return
        for homework in self.submitted_homeworks:
            print(f"    - {homework.title} ({homework.status})")


class Teacher:
    """Преподаватель курса."""

    def __init__(self, name, email):
        self.name = name
        self.email = email

    def display_info(self):
        """Показать информацию о преподавателе."""
        print(f"Преподаватель: {self.name} ({self.email})")

    def start_review(self, homework):
        """Начать проверку домашнего задания."""
        homework.start_review()
        if homework.status == STATUS_IN_REVIEW:
            print(f"  Преподаватель {self.name} начал проверку «{homework.title}».")

    def accept_homework(self, homework, grade, feedback):
        """Принять домашнее задание, поставить оценку и оставить комментарий."""
        if homework.accept(grade, feedback):
            print(f"  Преподаватель {self.name} принял «{homework.title}», оценка: {grade}.")

    def send_for_revision(self, homework, feedback):
        """Отправить домашнее задание на доработку с комментарием."""
        if homework.send_for_revision(feedback):
            print(f"  Преподаватель {self.name} отправил «{homework.title}» на доработку.")


class Course:
    """Учебный курс."""

    def __init__(self, title, description, teacher):
        self.title = title
        self.description = description
        self.teacher = teacher
        self.lessons = []
        self.students = []

    def add_lesson(self, lesson):
        """Добавить урок в курс."""
        self.lessons.append(lesson)

    def add_student(self, student):
        """Добавить студента на курс."""
        if student not in self.students:
            self.students.append(student)
            print(f"  Студент {student.name} записан на курс «{self.title}».")

    def show_lessons(self):
        """Показать все уроки курса."""
        print(f"  Уроки курса «{self.title}»:")
        for lesson in self.lessons:
            print(f"    - {lesson.title} ({lesson.topic})")

    def show_students(self):
        """Показать всех студентов курса."""
        print(f"  Студенты курса «{self.title}»:")
        for student in self.students:
            print(f"    - {student.name} ({student.email})")

    def display_info(self):
        """Показать информацию о курсе."""
        print(f"Курс: {self.title}")
        print(f"  Описание: {self.description}")
        print(f"  Преподаватель: {self.teacher.name}")
        print(f"  Уроков: {len(self.lessons)}, студентов: {len(self.students)}")


class ProgressTracker:
    """Анализ прогресса студента по курсу."""

    def __init__(self, course, student):
        self.course = course
        self.student = student

    def _get_course_homeworks(self):
        """Собрать все домашние задания курса (вспомогательный метод)."""
        homeworks = []
        for lesson in self.course.lessons:
            if lesson.homework is not None:
                homeworks.append(lesson.homework)
        return homeworks

    def calculate_completed_lessons_percent(self):
        """Посчитать процент пройденных уроков."""
        total = len(self.course.lessons)
        if total == 0:
            return 0.0
        completed = sum(
            1 for lesson in self.course.lessons if lesson in self.student.completed_lessons
        )
        return round(completed / total * 100, 1)

    def calculate_submitted_homeworks_percent(self):
        """Посчитать процент домашних заданий, которые студент отправил на проверку."""
        homeworks = self._get_course_homeworks()
        total = len(homeworks)
        if total == 0:
            return 0.0
        submitted = sum(1 for hw in homeworks if hw in self.student.submitted_homeworks)
        return round(submitted / total * 100, 1)

    def calculate_accepted_homeworks_percent(self):
        """Посчитать процент домашних заданий, которые преподаватель принял."""
        homeworks = self._get_course_homeworks()
        total = len(homeworks)
        if total == 0:
            return 0.0
        accepted = sum(1 for hw in homeworks if hw.status == STATUS_ACCEPTED)
        return round(accepted / total * 100, 1)

    def show_progress_report(self):
        """Показать общий отчёт по прогрессу студента."""
        lessons_percent = self.calculate_completed_lessons_percent()
        submitted_percent = self.calculate_submitted_homeworks_percent()
        accepted_percent = self.calculate_accepted_homeworks_percent()

        print()
        print("=" * 50)
        print(f"Отчёт о прогрессе: {self.student.name} — курс «{self.course.title}»")
        print("=" * 50)
        print(f"  Пройдено уроков:        {lessons_percent}%")
        print(f"  Сдано домашних заданий: {submitted_percent}%")
        print(f"  Принято преподавателем: {accepted_percent}%")
        print("=" * 50)


# --- Демонстрационный сценарий ---

if __name__ == "__main__":
    print("=== Учебный трекер курса — демонстрация ===\n")

    # Создаём преподавателя и студента
    teacher = Teacher("Анна Петрова", "anna.petrova@school.ru")
    student = Student("Иван Смирнов", "ivan.smirnov@student.ru")

    teacher.display_info()
    student.display_info()
    print()

    # Создаём курс
    course = Course(
        "Основы Python",
        "Введение в программирование на Python для начинающих",
        teacher,
    )

    # Создаём уроки и домашние задания
    lesson1 = Lesson("Введение в Python", "Синтаксис и переменные", 45)
    hw1 = Homework("Первая программа", "Написать программу Hello, World!")
    lesson1.add_homework(hw1)

    lesson2 = Lesson("Типы данных", "Числа, строки, списки", 60)
    hw2 = Homework("Работа со списками", "Создать список из 5 чисел и вывести сумму")
    lesson2.add_homework(hw2)

    lesson3 = Lesson("Условия и циклы", "if, for, while", 50)
    hw3 = Homework("Угадай число", "Реализовать простую игру с циклом while")
    lesson3.add_homework(hw3)

    # Добавляем уроки в курс и студента на курс
    course.add_lesson(lesson1)
    course.add_lesson(lesson2)
    course.add_lesson(lesson3)
    course.add_student(student)
    course.display_info()
    print()

    # Студент проходит несколько уроков
    print("--- Прохождение уроков ---")
    student.complete_lesson(lesson1)
    student.complete_lesson(lesson2)
    student.complete_lesson(lesson2)  # повтор — не добавится дважды
    student.show_completed_lessons()
    print()

    # Студент сдаёт домашние задания
    print("--- Сдача домашних заданий ---")
    student.submit_homework(hw1)
    student.submit_homework(hw2)
    student.submit_homework(hw3)
    student.show_submitted_homeworks()
    print()

    # Преподаватель проверяет: одно задание — на доработку
    print("--- Проверка преподавателем ---")
    teacher.start_review(hw1)
    teacher.send_for_revision(hw1, "Добавьте комментарии к коду и сохраните файл с расширением .py")
    hw1.display_info()
    print()

    # Студент дорабатывает и пересдаёт
    print("--- Повторная сдача после доработки ---")
    student.resubmit_homework(hw1)
    hw1.display_info()
    print()

    # Преподаватель принимает пересданную работу и ставит оценку
    print("--- Принятие работы и оценка ---")
    teacher.start_review(hw1)
    teacher.accept_homework(hw1, 9, "Отлично! Код читаемый, задание выполнено полностью.")

    # Принимаем остальные домашние задания
    teacher.start_review(hw2)
    teacher.accept_homework(hw2, 8, "Хорошая работа, можно улучшить имена переменных.")
    teacher.start_review(hw3)
    teacher.accept_homework(hw3, 10, "Превосходно!")

    print()
    student.show_submitted_homeworks()
    student.complete_lesson(lesson3)
    print()

    # Итоговый прогресс
    tracker = ProgressTracker(course, student)
    tracker.show_progress_report()
