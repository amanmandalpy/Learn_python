import unittest

from student import create_students

class StudentManagementTest(unittest.TestCase):

    def test_valid_student_creation(self):
        result = create_students("aman", 20)
        self.assertEqual(result, {"name": "aman", "age":20})

    def test_empty_name_raise_error(self):
        with self.assertRaises(ValueError):
            create_students("", 20)


    def test_age_below_limit_raises_error(self):
        with self.assertRaises(ValueError):
            create_students("Aman", 4)

    def test_age_above_limit_raises_error(self):
        with self.assertRaises(ValueError):
            create_students("Rahul", 101)

  # Test Case 5: Agar naam sirf spaces ho ("   ") toh Error aana chahiye
    def test_whitespace_name_raises_error(self):
        with self.assertRaises(ValueError):
            create_students("   ", 18)


if __name__ == "__main__":
    unittest.main()