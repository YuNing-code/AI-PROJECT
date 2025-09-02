import os
from google.genai import types
from functions.writeFile import schema_write_file
from functions.getFileContent import schema_get_file_content
from functions.runPythonFile import schema_run_python_file

def get_files_info(working_directory, directory="."):
    try:
        #Resolve the permitted working directory to its absolute path
        working_dir_abs = os.path.abspath(working_directory)

        #Resolve the target directory to its absolute path
        target_dir_abs = os.path.abspath(os.path.join(working_directory,directory))

        if not target_dir_abs.startswith(working_dir_abs):
            return(
                f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
            )
        if not os.path.isdir(target_dir_abs):
            return(
                f'Error: "{directory}" is not a directory'
            )

        #Build a list of formatted strings for each item in the directory
        info_lines = []
        item_names = os.listdir(target_dir_abs)
        #Sort items by name for consistent, predictable output
        for item_name in sorted(item_names):
            # Use os.path.join() to create the full path for each item
            full_item_path = os.path.join(target_dir_abs,item_name)

            is_dir = os.path.isdir(full_item_path)
            file_size = os.path.getsize(full_item_path)

            info_lines.append(
                f"- {item_name}: file_size={file_size} bytes, is_dir={is_dir}"
            )
        if directory == "." : directory = "current"
        title = f"Result for {directory } directory:" 
        file_listing = "\n".join(info_lines)
        return f"{title}\n{file_listing}"
    
    except FileNotFoundError:
        return f'Error: The directory "{target_dir_abs}" does not exist.'
    except PermissionError:
        return f'Error: Permission denied to access "{target_dir_abs}".'
    except Exception as e:
        #Catch any other potential errors from the standard library
        return f"Error: An unexpected error occurred:{e}"
    

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,schema_write_file,schema_get_file_content,schema_run_python_file
    ]
)