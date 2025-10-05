from google.genai import types

from .get_files_info import get_files_info, schema_get_files_info
from .get_file_content import get_file_content, schema_get_file_content
from .write_file import write_file, schema_write_file
from .run_python_file import run_python_file, schema_run_python_file

def call(fun_call, work_dir, verbose=False):
    name, args = fun_call.name, fun_call.args
    if verbose:
        print(f"call {name}({args}) [wd={work_dir}]")
    else:
        print(f"call {name}")
    def do_call():
        match name:
            case "get_files_info":
                return get_files_info(work_dir, **args)
            case "get_file_content":
                return get_file_content(work_dir, **args)
            case "write_file":
                return write_file(work_dir, **args)
            case "run_python_file":
                return run_python_file(work_dir, **args)
            case _:
                raise KeyError(name)
    try:
        result = do_call()
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=name,
                    response={"result": result},
                )
            ],
        )
    except KeyError:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=name,
                    response={"error": f"Unknown function: {name}"},
                )
            ],
        )
            

