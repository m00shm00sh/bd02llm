import os
import sys
from dotenv import load_dotenv
from google.genai import Client, types
from functions import schema_get_files_info, schema_get_file_content, schema_run_python_file, schema_write_file, call

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")

funcs = types.Tool(function_declarations=[
    schema_get_files_info,
    schema_get_file_content,
    schema_run_python_file,
    schema_write_file,
])

client = Client(api_key=api_key)
verbose = sys.argv[2] == '--verbose' if len(sys.argv) > 2 else False
system_prompt="""
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

messages = [sys.argv[1]]

for _ in range(20):
    try:
        response = client.models.generate_content(
            model='gemini-2.0-flash-001',
            contents=messages,
            config=types.GenerateContentConfig(tools=[funcs], system_instruction=system_prompt)
        )
        for c in response.candidates:
            messages.append(c.content)
        if not response.function_calls:
            print(response.text)
            break
        for fc in response.function_calls:
            res = call(fc, "./calculator", verbose)
            messages.append(res.parts[0])
    except Exception as e:
        print(e)
        break

