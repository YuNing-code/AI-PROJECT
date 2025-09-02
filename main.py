import os
import sys
from dotenv import load_dotenv
from google.genai import types
from google import genai
from functions.getFilesInfo import available_functions
from functions.callFunction import call_function

model_name= "gemini-2.0-flash-001"
user_prompt = sys.argv[1]
system_prompt = """
You are a helpful AI coding agent. Your goal is to assist the user with their request.
You are currently operating in the working directory: './calculator'. All file paths provided must be relative to this directory.

First, analyze the user's request to determine its intent.
- If the request requires interacting with the file system (listing files, reading content, writing files, or running scripts), you MUST use one of the available functions to accomplish the task.
- If the request is a general question, a greeting, or a query unrelated to the provided tools, you should provide a direct, helpful text answer.

Do not explain your plan. Your output should be either a function call or the final text answer.
"""
# is_verbose = "--verbose" in sys.argv
MAX_ITERATIONS = 20
messages = [
    types.Content(role="user",parts=[types.Part(text=user_prompt)])
]
load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)

for i in range(MAX_ITERATIONS):
    print(f"--- Agent Interation {i+1}/{MAX_ITERATIONS}  ----")
    try:
        response = client.models.generate_content(
            model=model_name,
            contents=messages,
            config=types.GenerateContentConfig(
                tools=[available_functions],system_instruction=system_prompt
            ))
        
        if not response or not response.candidates:
            print("Model returned no valid response.Exiting.")
            break

        candidate_content = response.candidates[0].content

        if candidate_content.parts and hasattr(candidate_content.parts[0],'text'):
            messages.append(candidate_content)
            final_text = candidate_content.parts[0].text
            print(f"LLM returned a final text response:\n{final_text}")
            break

        elif candidate_content.parts and hasattr(candidate_content.parts[0],'function_call'):
            function_call_part = response.candidates[0].content.parts[0].function_call
            print(f"LLM wants to call function: {function_call_part.name}({function_call_part.args})")
            
            if function_call_part.name in available_functions:

                print(f"Executing tool: {function_call_part.name}")
                function_result = call_function(function_call_part)

                print("\n--- Tool Result ----")
                print(function_result)
                print("----------------------")

                messages.append(types.Content(
                    role="model",
                    parts=function_call_part
                ))

                messages.append(types.Content(
                    role="user",
                    parts=[types.FunctionResponse(name=function_call_part.name,response=function_result)]
                ))
            else:
                print(f"Error: Unknown function '{function_call_part.name}' requested by the model.")
                break
        else:
            print("Model returned an unexcepected response type.Exiting.")
            break
    except Exception as e:
        print(f"\n--- An error occurred ---")
        print(f"Error: {e}")
        break
else:
    print(f"--- Max iterations ({MAX_ITERATIONS}) reached. Exiting. ---")

# if is_verbose:
#     print(f"User prompt: {user_prompt}")
#     print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
#     print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

