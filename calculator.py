def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def mul(a,b):
    return a*b
def div(a,b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b
print("Simple calculator")
lp=""
while lp != "q":
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        op = input("Enter operation (+, -, *, /): ")
        
        if op == "+":
            print(f"{a} + {b} = {add(a, b)}")
        elif op == "-":
            print(f"{a} - {b} = {sub(a, b)}")
        elif op == "*":
            print(f"{a} * {b} = {mul(a, b)}")
        elif op == "/":
            print(f"{a} / {b} = {div(a, b)}")
        else:
            print("Invalid operation")
    except ValueError as e:
        print(f"Error: {e}")
    lp = input("Press q to quit or any key to continue: ")