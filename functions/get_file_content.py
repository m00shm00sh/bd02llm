from os import listdir, path
from google.genai import types

def get_file_content(working_directory, file_path, read_limit=10_000):
    abs_w = path.abspath(working_directory)
    abs_p = path.abspath(path.join(working_directory, file_path))
    if not abs_p.startswith(abs_w):
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    if not path.isfile(abs_p):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    with open(abs_p, 'r') as f:
        try:
            text = f.read(read_limit)
            if path.getsize(text) > read_limit:
                text += f'[...File "{file_path}" truncated at {read_limit} characters]'
            return text
        except Exception as e:
            return f'Error reading file: {e}'

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Read contents of a specified file up to a limit, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The filename to read from, relative to the working directory.",
            ),
        },
    ),
)
