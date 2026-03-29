import os
import subprocess
from google.genai import types
from functions.get_target import get_target


def run_python_file(working_directory, file_path, args=None):
    target, err = get_target(working_directory, file_path, "execute")

    if err:
        return err

    if not os.path.isfile(target):
        return f'Error: "{file_path}" does not exist or is not a regular file'

    if not target.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file'

    command = ["python3", target]

    if args:
        command.extend(args)

    result = ""

    try:
        process = subprocess.run(command, cwd=working_directory, capture_output=True, text=True, timeout=30)

        if process.returncode != 0:
            result += f"Process exited with code {process.returncode}\n"

        if not process.stdout and not process.stderr:
            result += "No output produced\n"

        result += f"STDOUT: {process.stdout}\nSTDERR: {process.stderr}"
    except Exception as e:
        return f"Error executing Python file: {e}"

    return result


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file and returns its output (STDOUT and STDERR)",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of command-line arguments to pass to the script",
            ),
        },
        required=["file_path"],
    ),
)
