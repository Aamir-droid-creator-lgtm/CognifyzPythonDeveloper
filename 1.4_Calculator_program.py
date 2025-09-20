'''
                          Task:Calculator program
Create a python program that acts as a basic calculator. It should prompt the
user to enter two numbers and an operator(+,-,*,/,%) and thendisplay the result of the operation
'''
def calculator(a, b, operator):
    if operator == '+':
        return a+b
    elif operator == '-':
        return a-b
    elif operator == '*':
        return a*b
    elif operator == '/':
        if b == 0:
            return "Error: Division by zero"
        return a/b
    elif operator == '%':
        if b == 0:
            return "Error: Module by zero"
        return a%b
    else:
        return "Invalid operator"
    
#Taking input from the user
try:
    num1 = float(input("Enter the first number:"))
    num2 = float(input("Enter the second number"))
    op = input("Enter an operator(+,-,*,/,%):")

    result = calculator(num1, num2, op)
    
    print("Result:", result)
except ValueError:
    print("Invalid input!")

