
"""test_gradebook.py: unit tests for gradebook.py."""

import tempfile
import unittest
from pathlib import Path

from gradebook import Course, GradeBook, Student, grade_for


class GradeTests(unittest.TestCase):

    # Existing test 1
    def test_90_is_a_plus(self):
        self.assertEqual(grade_for(90), 'A+')

    # Existing test 2
    def test_average_of_three(self):
        student = Student('R01', 'Test Student')
        for code, mark in [('DS', 80), ('DB', 90), ('OS', 85)]:
            student.add_mark(code, mark)
        self.assertEqual(student.average(), 85.0)

    # New test 3
    def test_80_is_a(self):
        self.assertEqual(grade_for(80), 'A')

    # New test 4
    def test_70_is_b(self):
        self.assertEqual(grade_for(70), 'B')

    # New test 5
    def test_invalid_mark(self):
        student = Student('R02', 'Arun')
        with self.assertRaises(ValueError):
            student.add_mark('DB', 101)

    # New test 6
    def test_empty_student_average(self):
        student = Student('R03', 'Priya')
        self.assertIsNone(student.average())

    # New test 7
    def test_course_average(self):
        student1 = Student('R04', 'Ram')
        student2 = Student('R05', 'Ravi')

        course = Course('DB', 'Database')
        course.enrol(student1)
        course.enrol(student2)

        course.add_mark('R04', 80)
        course.add_mark('R05', 90)

        self.assertEqual(course.average(), 85.0)


if __name__ == '__main__':
    unittest.main()
