from functions.writeFile import write_file
from functions.runPythonFile import run_python_file

print(run_python_file("calculator","main.py"))

print("---------------------------------------------------------")

print(run_python_file("calculator","main.py", ["3 + 5"]))
print("---------------------------------------------------------")

print(run_python_file("calculator","tests.py"))
print("---------------------------------------------------------")

print(run_python_file("calculator","../main.py"))
print("---------------------------------------------------------")

print(run_python_file("calculator","nonexistent.py"))





