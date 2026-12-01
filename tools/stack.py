"""A tiny stack machine for trying out bytecode by hand (lesson H0).

    python3 tools/stack.py x=10

Then type one instruction per line and watch the stack after each step:

    LOAD_CONST 3        push the number 3
    LOAD_NAME x         push the value of name x
    BINARY_OP *         pop two values, compute, push the result
    STORE_NAME y        pop the top value and save it under the name y

BINARY_OP also accepts the numbers that `dis` prints:  0 = +   5 = *   10 = -   11 = /
Empty line or Ctrl+D ends.

Simplified: real CPython bytecode has more instructions and refers to constants
and names by index (LOAD_CONST 0 (5)); here you write the value directly.
"""
import sys

OPS = {"+": lambda a, b: a + b, "*": lambda a, b: a * b,
       "-": lambda a, b: a - b, "/": lambda a, b: a / b}
CODES = {"0": "+", "5": "*", "10": "-", "11": "/"}  # numbers as shown by dis

names = {}
for arg in sys.argv[1:]:                 # x=10 y=2 ...
    k, v = arg.split("=")
    names[k] = float(v) if "." in v else int(v)
stack = []

def step(line):
    op, _, arg = line.strip().partition(" ")
    op, arg = op.upper(), arg.strip()
    if op == "LOAD_CONST":
        stack.append(float(arg) if "." in arg else int(arg))
    elif op == "LOAD_NAME":
        if arg not in names:
            raise ValueError(f"name '{arg}' has no value (start with {arg}=...)")
        stack.append(names[arg])
    elif op == "BINARY_OP":
        sym = CODES.get(arg, arg)
        if sym not in OPS:
            raise ValueError(f"unknown operation '{arg}'")
        if len(stack) < 2:
            raise ValueError("BINARY_OP needs two values on the stack")
        b = stack.pop()                  # top of stack = right operand
        a = stack.pop()
        stack.append(OPS[sym](a, b))
        return f"{a} {sym} {b}"
    elif op == "STORE_NAME":
        if not stack:
            raise ValueError("STORE_NAME needs a value on the stack")
        names[arg] = stack.pop()
        return f"{arg} = {names[arg]}"
    else:
        raise ValueError(f"unknown instruction '{op}'")

interactive = sys.stdin.isatty()
print("Names:", names or "none", "| instructions: LOAD_CONST, LOAD_NAME, BINARY_OP, STORE_NAME")
while True:
    try:
        line = input("> " if interactive else "")
    except EOFError:
        break
    if not line.strip():
        break
    if not interactive:
        print(">", line)
    try:
        note = step(line)
        print(f"   stack: {stack}" + (f"    ({note})" if note else ""))
    except ValueError as e:
        print("   error:", e)
print("Names at the end:", names)
