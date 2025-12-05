def compute(operation, num1, num2=1):
    if operation == "add":
        return num1 + num2
    elif operation == "multiply":
        return num1 * num2
    elif operation == "subtract":
        return num1 - num2
    else:
        return "Invalid operation"

print(compute("add", 6, 28))
print(compute("multiply", num1=3, num2=4))
print(compute("subtract", 5))
print(compute("divide", 4, 2))
