import unittest
from functions.run_python_file import run_python_file


class TestPythonExec(unittest.TestCase):
    def test_main_no_args(self):
        result = run_python_file("calculator", "main.py")
        print(f"\nResult for test_main_no_args:\n{result}")
        self.assertEqual(
            result,
            "STDOUT: Calculator App\nUsage: python main.py \"<expression>\"\nExample: python main.py \"3 + 5\"\n\nSTDERR: ",
        )

    def test_main_with_args(self):
        # run_python_file("calculator", "main.py", ["3 + 5"])
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        print(f"\nResult for test_main_with_args:\n{result}")
        self.assertEqual(
            result,
            'STDOUT: {\n  "expression": "3 + 5",\n  "result": 8\n}\n\nSTDERR: ',
        )

    def test_run_tests(self):
        # run_python_file("calculator", "tests.py")
        result = run_python_file("calculator", "tests.py")
        print(f"\nResult for test_run_tests:\n{result}")
        self.assertIn("STDOUT: \nSTDERR: .........", result)
        self.assertIn("Ran 9 tests", result)
        self.assertIn("OK", result)

    def test_outside_directory(self):
        # run_python_file("calculator", "../main.py")
        result = run_python_file("calculator", "../main.py")
        print(f"\nResult for test_outside_directory:\n{result}")
        self.assertEqual(
            result,
            'Error: Cannot execute "../main.py" as it is outside the permitted working directory',
        )

    def test_nonexistent_file(self):
        # run_python_file("calculator", "nonexistent.py")
        result = run_python_file("calculator", "nonexistent.py")
        print(f"\nResult for test_nonexistent_file:\n{result}")
        self.assertEqual(
            result,
            'Error: "nonexistent.py" does not exist or is not a regular file',
        )

    def test_invalid_extension(self):
        # run_python_file("calculator", "lorem.txt")
        result = run_python_file("calculator", "lorem.txt")
        print(f"\nResult for test_invalid_extension:\n{result}")
        self.assertEqual(
            result,
            'Error: "lorem.txt" is not a Python file',
        )


if __name__ == "__main__":
    unittest.main()
