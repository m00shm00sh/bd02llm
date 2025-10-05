from os import listdir, path
from google.genai import types
def write_file(working_directory, file_path, content):
    abs_w = path.abspath(working_directory)
    abs_p = path.abspath(path.join(working_directory, file_path))
    if not abs_p.startswith(abs_w):
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
    if path.exists(abs_p) and not path.isfile(abs_p):
        return f'Error: File is not a regular file: "{file_path}"'
    try:
        with open(abs_p, 'w') as f:
            f.write(content)
        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error writing file: {e}'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite contents of a specified file with content, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The filename to write to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The new contents of the file",
            ),
        },
    ),
)
