import sys

a = float(sys.argv[1])
op = sys.argv[2]
b = float(sys.argv[3])

if op == "+":
    print("Result:", a + b)
elif op == "-":
    print("Result:", a - b)
elif op == "*":
    print("Result:", a * b)
elif op == "/":
    print("Cannot divide by zero" if b == 0 else f"Result: {a / b}")
else:
    print("Invalid operator")
