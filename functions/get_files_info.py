from os import listdir, path
from google.genai import types

def get_files_info(working_directory, directory="."):
    abs_w = path.abspath(working_directory)
    abs_d = path.abspath(path.join(working_directory, directory))
    if not abs_d.startswith(abs_w):
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not path.isdir(abs_d):
        return f'Error: "{directory}" is not a directory'
    def do_file(filename):
        f_path = path.join(abs_d, filename)
        is_dir = path.isdir(f_path)
        size = path.getsize(f_path)
        return f"- {filename}: file_size={size} bytes, is_dir={is_dir}"
    try:
        return "\n".join(do_file(f) for f in listdir(abs_d))
    except Exception as e:
        return f'Error listing files: {e}'

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
