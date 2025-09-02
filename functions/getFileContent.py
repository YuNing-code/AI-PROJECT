import os
from google.genai import types

def get_file_content(working_directory, file_path):
        working_directory_abs = os.path.abspath(working_directory)
        file_path_abs = os.path.abspath(os.path.join(working_directory,file_path))

        if not file_path_abs.startswith(working_directory_abs):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_path_abs):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        try:
            MAX_CHARS = 10000
            with open(file_path_abs,"r") as f:
                file_content_string  = f.read()
                if len(file_content_string) > MAX_CHARS:
                    truncated_content = file_content_string[:MAX_CHARS]
                    return truncated_content + f'\n... File "{file_path}" truncated at 10000 characters'
            # If the file is not too long, return its full content
            return file_content_string
        
        except Exception as e:
            return f"Error: An unexpected error occurred:{e}"

schema_get_file_content = types.FunctionDeclaration(
    name="get_files_content",
    description="get the content of the file with limited size, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to get content, relative to the working directory. If not provided,  If not provided, file is in the working directory itself.",
            ),
        },
    ),
)