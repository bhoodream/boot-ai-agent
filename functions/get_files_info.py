import os
from pathlib import Path


def get_files_info(working_directory, directory="."):
    try:
        abs_working_dir = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(abs_working_dir, directory))
    except Exception:
        return f"Error: неудачное получение путей {target_dir}"

    if not os.path.isdir(target_dir):
        return f'Error: "{directory}" is not a directory'

    if os.path.commonpath([abs_working_dir, target_dir]) != abs_working_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

    dir = Path(target_dir)
    result = []

    try:
        for file in dir.iterdir():
            result.append(
                f"- {file.name}: file_size={file.stat().st_size} bytes, is_dir={file.is_dir()}",
            )
    except Exception:
        return f"Error: неудачное получение содержимого {target_dir}"

    return f"Result for \"{directory}\" directory:\n{"\n".join(result)}"
