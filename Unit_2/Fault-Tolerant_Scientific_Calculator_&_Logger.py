# Name: Ayushi Kumari
# ERP: RU-25-10362
# Unit: 2
# Question: 2.3 - Fault-Tolerant Scientific Calculator & Logger

import math


class NegativeSqrtError(Exception):
    """Raised when square root of a negative number is requested."""


history = [] 


def calculate(op, a, b=None):
    if op == "add":
        return a + b
    if op == "sub":
        return a - b
    if op == "mul":
        return a * b
    if op == "div":
        return a / b  
    if op == "pow":
        return math.pow(a, b)  
    if op == "sqrt":
        if a < 0:
            raise NegativeSqrtError("Cannot take square root of a negative number.")
        return math.sqrt(a)
    if op == "log":
        return math.log(a) if b is None else math.log(a, b)  
    if op in ("sin", "cos", "tan"):
        return round(getattr(math, op)(math.radians(a)), 10)
    raise ValueError("Unknown operation.")


MENU = """
===== Scientific Calculator =====
add, sub, mul, div, pow  -> two numbers
sqrt, log, sin, cos, tan -> one number (angles in degrees)
history -> show history | quit -> exit
"""
BINARY = {"add", "sub", "mul", "div", "pow"}
UNARY = {"sqrt", "log", "sin", "cos", "tan"}


def main():
    print(MENU)
    while True:
        op = input("\nOperation: ").strip().lower()
        if op == "quit":
            break
        if op == "history":
            if not history:
                print("No history yet.")
            for i, h in enumerate(history, 1):
                print(f"{i}. {h['expr']} = {h['result']}")
            continue
        if op not in BINARY | UNARY:
            print("Unknown operation.")
            continue
        try:
            a = float(input("First number : "))
            b = float(input("Second number: ")) if op in BINARY else None
            result = calculate(op, a, b)
        except ValueError as e:
            print("ValueError:", e if str(e) else "invalid input")
        except ZeroDivisionError:
            print("ZeroDivisionError: cannot divide by zero.")
        except OverflowError:
            print("OverflowError: result too large.")
        except NegativeSqrtError as e:
            print("NegativeSqrtError:", e)
        else:
            expr = f"{op}({a}{', ' + str(b) if b is not None else ''})"
            history.append({"expr": expr, "result": result})
            print("Result:", result)
        finally:
            print(f"[Audit] Operations attempted: {op!r} | Valid calculations so far: {len(history)}")


if __name__ == "__main__":
    main()



'''OUTPUT

===== Scientific Calculator =====
add, sub, mul, div, pow  -> two numbers
sqrt, log, sin, cos, tan -> one number (angles in degrees)
history -> show history | quit -> exit


Operation: add
First number : 34
Second number: 45
Result: 79.0
[Audit] Operations attempted: 'add' | Valid calculations so far: 1

Operation: sub
First number : 34
Second number: 23
Result: 11.0
[Audit] Operations attempted: 'sub' | Valid calculations so far: 2

Operation: mul
First number : 34
Second number: 45
Result: 1530.0
[Audit] Operations attempted: 'mul' | Valid calculations so far: 3

Operation: div
First number : 23
Second number: 45
Result: 0.5111111111111111
[Audit] Operations attempted: 'div' | Valid calculations so far: 4

Operation: pow
First number : 45
Second number: 34
Result: 1.618920298314732e+56
[Audit] Operations attempted: 'pow' | Valid calculations so far: 5

Operation: sqrt
First number : 34
Result: 5.830951894845301
[Audit] Operations attempted: 'sqrt' | Valid calculations so far: 6

Operation: log
First number : 56
Result: 4.02535169073515
[Audit] Operations attempted: 'log' | Valid calculations so far: 7

Operation: sin
First number : 45
Result: 0.7071067812
[Audit] Operations attempted: 'sin' | Valid calculations so far: 8

Operation: cos
First number : 56
Result: 0.5591929035
[Audit] Operations attempted: 'cos' | Valid calculations so far: 9

Operation: tan
First number : 78
Result: 4.7046301095
[Audit] Operations attempted: 'tan' | Valid calculations so far: 10

Operation: history
1. add(34.0, 45.0) = 79.0
2. sub(34.0, 23.0) = 11.0
3. mul(34.0, 45.0) = 1530.0
4. div(23.0, 45.0) = 0.5111111111111111
5. pow(45.0, 34.0) = 1.618920298314732e+56
6. sqrt(34.0) = 5.830951894845301
7. log(56.0) = 4.02535169073515
8. sin(45.0) = 0.7071067812
9. cos(56.0) = 0.5591929035
10. tan(78.0) = 4.7046301095

Operation: quit
'''