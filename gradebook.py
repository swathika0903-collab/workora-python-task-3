
"""gradebook.py: students, courses and the grade book that holds them, saved as JSON."""

from __future__ import annotations

import json
from pathlib import Path

GRADE_TABLE = [
    (90, 'A+', 'Outstanding'),
    (80, 'A', 'Excellent'),
    (70, 'B', 'Very good'),
    (60, 'C', 'Good'),
    (50, 'D', 'Fair'),
    (40, 'E', 'Pass'),
    (0, 'F', 'Not yet passed'),
]

MAX_MARK = 100


# TODO 1: grades
def grade_for(average: float) -> str:
    if isinstance(average, bool) or not isinstance(average, (int, float)):
        raise ValueError("Average must be a number")

    if average < 0 or average > 100:
        raise ValueError("Average must be between 0 and 100")

    for minimum, grade, description in GRADE_TABLE:
        if average >= minimum:
            return grade


class Student:
    """One student with roll number, name and marks."""

    def __init__(self, roll_no: str, name: str):
        self.roll_no = roll_no
        self.name = name
        self.marks: dict[str, float] = {}

    def __repr__(self):
        return f'Student({self.roll_no!r}, {self.name!r})'

    # TODO 2: adding a mark
    def add_mark(self, course_code: str, mark: float):
        if isinstance(mark, bool) or not isinstance(mark, (int, float)):
            raise ValueError("Mark must be a number")

        if mark < 0 or mark > MAX_MARK:
            raise ValueError("Mark must be between 0 and 100")

        self.marks[course_code] = mark

    # TODO 3: average and grade
    def average(self) -> float | None:
        if not self.marks:
            return None

        return round(sum(self.marks.values()) / len(self.marks), 2)

    def grade(self) -> str | None:
        avg = self.average()

        if avg is None:
            return None

        return grade_for(avg)

    # TODO 5: JSON
    def to_dict(self) -> dict:
        return {
            'roll_no': self.roll_no,
            'name': self.name,
            'marks': self.marks.copy()
        }

    @classmethod
    def from_dict(cls, data: dict) -> Student:
        student = cls(data['roll_no'], data['name'])

        for course_code, mark in data['marks'].items():
            student.add_mark(course_code, mark)

        return student


class Course:
    """One course and its enrolled students."""

    def __init__(self, code: str, title: str):
        self.code = code
        self.title = title
        self.students: list[Student] = []

    def __repr__(self):
        return f'Course({self.code!r}, {self.title!r})'

    # TODO 4: the course
    def enrol(self, student: Student):
        for existing in self.students:
            if existing.roll_no == student.roll_no:
                raise ValueError(
                    f'Student {student.roll_no} is already enrolled'
                )

        self.students.append(student)

    def add_mark(self, roll_no: str, mark: float):
        for student in self.students:
            if student.roll_no == roll_no:
                student.add_mark(self.code, mark)
                return

        raise ValueError(f'Student {roll_no} is not enrolled')

    def average(self) -> float | None:
        marks = [
            student.marks[self.code]
            for student in self.students
            if self.code in student.marks
        ]

        if not marks:
            return None

        return round(sum(marks) / len(marks), 2)

    def to_dict(self) -> dict:
        return {
            'code': self.code,
            'title': self.title,
            'roll_nos': [student.roll_no for student in self.students]
        }


class GradeBook:
    """Every student and every course, saved as JSON."""

    def __init__(self, name: str = 'Grade book'):
        self.name = name
        self.students: dict[str, Student] = {}
        self.courses: dict[str, Course] = {}

    def add_student(self, student: Student) -> Student:
        if student.roll_no in self.students:
            raise ValueError(
                f'there is already a student with roll number {student.roll_no}'
            )

        self.students[student.roll_no] = student
        return student

    def add_course(self, course: Course) -> Course:
        if course.code in self.courses:
            raise ValueError(
                f'there is already a course with code {course.code}'
            )

        self.courses[course.code] = course
        return course

    def to_dict(self) -> dict:
        return {
            'name': self.name,
            'students': [s.to_dict() for s in self.students.values()],
            'courses': [c.to_dict() for c in self.courses.values()]
        }

    @classmethod
    def from_dict(cls, data: dict) -> GradeBook:
        book = cls(data.get('name', 'Grade book'))

        for item in data['students']:
            book.add_student(Student.from_dict(item))

        for item in data['courses']:
            course = book.add_course(
                Course(item['code'], item['title'])
            )

            for roll_no in item['roll_nos']:
                if roll_no not in book.students:
                    raise ValueError(
                        f'{item["code"]} lists {roll_no}, '
                        f'who is not in the students list'
                    )

                course.enrol(book.students[roll_no])

        return book

    def save(self, path: Path):
        Path(path).write_text(
            json.dumps(self.to_dict(), indent=2) + '\n',
            encoding='utf-8'
        )

    @classmethod
    def load(cls, path: Path) -> GradeBook:
        return cls.from_dict(
            json.loads(Path(path).read_text(encoding='utf-8'))
        )
