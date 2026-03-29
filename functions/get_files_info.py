import os
from pathlib import Path

from google.genai import types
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


schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
            ),
        },
    ),
)
