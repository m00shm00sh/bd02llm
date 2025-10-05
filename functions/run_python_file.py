from os import path
from subprocess import run
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    abs_w = path.abspath(working_directory)
    abs_p = path.abspath(path.join(working_directory, file_path))
    if not abs_p.startswith(abs_w):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not path.exists(abs_p):
        return f'Error: File "{file_path}" not found.'
    if not abs_p.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'
    compl = run(['python', file_path, *args], cwd=working_directory, text=True, timeout=30, capture_output=True)
    out = ''
    if compl.stdout:
        out = "STDOUT: " + compl.stdout
    if compl.stderr:
        if out:
            out += "\n"
        out += "STDERR: " + compl.stderr
    rc = ''
    if not out:
        out = 'No output produced.'
    if compl.returncode:
        if out:
            out += "\n"
        out += f'Process exited with code {compl.returncode}'
    return out

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Run a specified python script, returning output and error, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The filename to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments for the script",
                ),
                description="Optional arguments for the script"
            )
        },
        required=["file_path"],
    ),
)
