import os

from google.genai import types
from config import MAX_CHARS
from functions.get_target import get_target


def get_file_content(working_directory, file_path):
    target, err = get_target(working_directory, file_path, "read")

    if err:
        return err

    if not os.path.isfile(target):
        return f'Error: File not found or is not a regular file "{file_path}"'

    try:
        with open(target, "r") as f:
            file_content_string = f.read(MAX_CHARS)

            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
    except Exception:
        return f'Error: Cant read file "{file_path}"'

    return file_content_string


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads and returns the content of a specified file relative to the working directory",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)
