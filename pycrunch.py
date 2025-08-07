from math import *

env = globals()
code = ""

while True:
    try:
        code = input(code)
        if code == "exit": break
        if "=" in code or "lambda" in code or code.startswith(("def ", "import ")):
            exec(code, env)
        else:
            code = eval(code, env)
    except Exception as exception:
        code = exception
