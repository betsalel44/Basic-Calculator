a = float(input("Please enter the first number: "))
b = float(input("Please enter the second number: "))
math_operation = input("Choose the mathematic operation: +,-,/ or *: ")
if math_operation == "+":
    result = a + b
    print(f"Result : {result}")
elif math_operation == "-":
    result = a - b
    print(f"Result : {result}")
elif math_operation == "/":
    if b != 0:
        result = a / b
        print(f"Result : {result}")
    else:
        print("Error : Division by zero")
elif math_operation == "*":
    result = a * b
    print(f"Result : {result}")
else:
    print("Operation not recognized")
