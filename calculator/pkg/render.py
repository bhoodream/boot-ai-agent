import json


from typing import Any


def format_json_output(expression: str, result: Any, indent: int = 2) -> str:
    if isinstance(result, (float, int)) and float(result).is_integer():
        result_to_dump = int(result)
    else:
        result_to_dump = result

    output_data = {
        "expression": expression,
        "result": result_to_dump,
    }
    return json.dumps(output_data, indent=indent)
