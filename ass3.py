def cal():
    a = float(input("Enter first number: "))
    operator = input("Enter operation (+, -, *, /): ")
    b = float(input("Enter second number: "))

    if operator == '+':
        print("Result:", a + b)
    elif operator == '-':
        print("Result:", a - b)
    elif operator == '*':
        print("Result:", a * b)
    elif operator == '/':
        if b != 0:
            print("Result:", a / b)
        else:
            print("Error! Division by zero.")
    else:
        print("Invalid operation.")
cal()