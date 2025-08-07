import math
import readline
from math import *

env = globals()

while True:
    try:
        code = input(">>> ")
        if "=" in code or "lambda" in code or code.startswith(("def ", "import ")):
            exec(code, env)
            print(code)
        else:
            out = eval(code, env)
            print(out)
    except Exception as exception:
        print("Error:", exception)
