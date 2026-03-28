import unittest
from functions.get_files_info import get_files_info


class TestFileInfo(unittest.TestCase):
    def test_current(self):
        result = """Result for "." directory:
- tests.py: file_size=1331 bytes, is_dir=False
- main.py: file_size=719 bytes, is_dir=False
- pkg: file_size=160 bytes, is_dir=True"""
        self.assertEqual(
            get_files_info("calculator", "."),
            result,
        )
        print(result)

    def test_pkg(self):
        result = """Result for "pkg" directory:
- render.py: file_size=413 bytes, is_dir=False
- __pycache__: file_size=128 bytes, is_dir=True
- calculator.py: file_size=1721 bytes, is_dir=False"""
        self.assertEqual(
            get_files_info("calculator", "pkg"),
            result,
        )
        print(result)

    def test_bin(self):
        result = """Error: Cannot list "/bin" as it is outside the permitted working directory"""
        self.assertEqual(
            get_files_info("calculator", "/bin"),
            result,
        )
        print(result)

    def test_parent(self):
        result = """Error: Cannot list "../" as it is outside the permitted working directory"""
        self.assertEqual(
            get_files_info("calculator", "../"),
            result,
        )
        print(result)


if __name__ == "__main__":
    unittest.main()
