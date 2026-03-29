import unittest
from functions.write_file import write_file


class TestFileWrite(unittest.TestCase):
    def test_write(self):
        result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        self.assertEqual(
            result,
            'Successfully wrote to "lorem.txt" (28 characters written)',
        )
        print(result)

    def test_write_dir(self):
        result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        self.assertEqual(
            result,
            'Successfully wrote to "pkg/morelorem.txt" (26 characters written)',
        )
        print(result)

    def test_out_of_working_dir(self):
        result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        self.assertEqual(
            result,
            'Error: Cannot write to "/tmp/temp.txt" as it is outside the permitted working directory',
        )
        print(result)


if __name__ == "__main__":
    unittest.main()
