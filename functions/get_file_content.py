import os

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


MAX_CHARS = 10_000
