import os
from pathlib import Path
from functions.get_target import get_target


def get_files_info(working_directory, directory="."):
    target, err = get_target(working_directory, directory, "list")

    if err:
        return err
    if not os.path.isdir(target):
        return f'Error: "{directory}" is not a directory'

    dir = Path(target)
    result = []

    try:
        for file in dir.iterdir():
            result.append(
                f"- {file.name}: file_size={file.stat().st_size} bytes, is_dir={file.is_dir()}",
            )
    except Exception:
        return f"Error: неудачное получение содержимого {target}"

    return f"Result for \"{directory}\" directory:\n{"\n".join(result)}"
