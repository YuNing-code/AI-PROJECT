import os
import subprocess
import sys
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
        try:
            working_directory_abs = os.path.abspath(working_directory)
            file_path_abs = os.path.abspath(os.path.join(working_directory,file_path))

            if not file_path_abs.startswith(working_directory_abs):
                return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
            if not os.path.exists(file_path_abs):
                return f'Error: File "{file_path}" not found.'
            if not file_path.endswith(".py"):
                return f'Error: "{file_path}" is not a Python file.'
            
            command = [sys.executable, file_path_abs, *args]
            completed_process = subprocess.run(
                 command,timeout=30,capture_output = True,text=True)
            
            if completed_process.stdout == None:
                return "No output produced."
            if completed_process.returncode != 0:
                return f'STDOUT:{completed_process.stdout}, STDERR:{completed_process.stderr} ' + "Process exited with code {completed_process.returncode}"
            return f'STDOUT:{completed_process.stdout}, STDERR:{completed_process.stderr} '
        
        except Exception as e:
             return f"Error: executing Python file: {e}"


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="run file end with '.py', constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="run file end with '.py' on the file_path, relative to the working directory. If not provided, error will be reported",
            ),
        },
    ),
)