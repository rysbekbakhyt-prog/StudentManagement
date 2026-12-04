import unittest
from student import Student

class TestStudent(unittest.TestCase):
    def test_student_creation(self):
        student = Student("101", "Ali", "IS-23", 3.5)
        self.assertEqual(student.student_id, "101")
        self.assertEqual(student.name, "Ali")
        self.assertEqual(student.group, "IS-23")
        self.assertEqual(student.gpa, 3.5)

    def test_student_display(self):
        student = Student("102", "Dana", "IS-24", 3.8)
        result = student.display()
        self.assertIn("Dana", result)
        self.assertIn("IS-24", result)

if __name__ == "__main__":
    unittest.main()
