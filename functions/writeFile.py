import os
from google.genai import types

def write_file(working_directory, file_path, content):
        try:
            working_directory_abs = os.path.abspath(working_directory)
            file_path_abs = os.path.abspath(os.path.join(working_directory,file_path))

            if not file_path_abs.startswith(working_directory_abs):
                return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            
            parent_dir = os.path.dirname(file_path_abs)
            if not os.path.exists(parent_dir):
                os.makedirs(parent_dir)
            
            with open(file_path_abs, 'w') as f:
                f.write(content)
                return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
        except Exception as e:
             return f'ERROR:{e}' 

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="write content to the file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="the file path, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content will be write to the file, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)