import os


def get_target(working_dir, pathname, isDir=True):
    try:
        abs_path = os.path.abspath(working_dir)
        target = os.path.normpath(os.path.join(abs_path, pathname))
    except Exception:
        return None, f"Error: неудачное получение путей {target}"

    if os.path.commonpath([abs_path, target]) != abs_path:
        return (
            None,
            f'Error: Cannot {'list' if isDir else 'read'} "{pathname}" as it is outside the permitted working directory',
        )

    return target, None
