import os
from functions.get_target import get_target


def write_file(working_directory, file_path, content):
    target, err = get_target(working_directory, file_path, "write to")

    if err:
        return err

    if os.path.isdir(target):
        return f'Error: Cannot write to "{file_path}" as it is a directory'

    try:
        os.makedirs(os.path.dirname(target), exist_ok=True)
    except Exception:
        return f'Error: Cant create dirs "{file_path}"'

    try:
        with open(target, "w") as f:
            f.write(content)
    except Exception:
        return f'Error: Cant write file "{file_path}"'

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
