import unittest
from functions.get_file_content import get_file_content


class TestFileContent(unittest.TestCase):
    def test_current(self):
        self.assertEqual(
            len(get_file_content("calculator", "lorem.txt")),
            10051,
        )

    def test_main(self):
        content = get_file_content("calculator", "main.py")
        self.assertEqual(
            "def main():" in content,
            True,
        )
        print(content)

    def test_calc(self):
        content = get_file_content("calculator", "pkg/calculator.py")
        self.assertEqual(
            "def _apply_operator(self, operators, values)" in content,
            True,
        )
        print(content)

    def test_bin(self):
        content = get_file_content("calculator", "/bin/cat")
        self.assertEqual(
            "Error: Cannot" in content,
            True,
        )
        print(content)

    def test_not_exists(self):
        content = get_file_content("calculator", "pkg/does_not_exist.py")
        self.assertEqual(
            "Error: File not found or is not a regular file" in content,
            True,
        )
        print(content)


if __name__ == "__main__":
    unittest.main()
