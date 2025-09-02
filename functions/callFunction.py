
from functions.writeFile import write_file
from functions.getFileContent import get_file_content
from functions.runPythonFile import run_python_file
from functions.getFilesInfo import get_files_info
from google.genai import types


def call_function(function_call_part, verbose=False):
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    print(f" - Calling function: {function_call_part.name}")
    
    toolbox = {
        "get_files_info": get_files_info,
        "write_file": write_file,
        "run_python_file": run_python_file,
        "get_files_content": get_file_content
    }

    function_name = function_call_part.name
    if function_name not in toolbox:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ],
        )
    function_to_call = toolbox[function_name]
    

    function_args = {key: value for key,value in function_call_part.args.items()}

    function_args["working_directory"] = "./calculator"

    #print(f"--------Executing function: {function_name} ------")

    function_result = function_to_call(**function_args)

    #print("-------- Function Result ------")
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result":function_result},
            )
        ],
    )