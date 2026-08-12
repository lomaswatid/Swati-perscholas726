# calc_with_functions.py

# Function to add two numbers
def add(a, b):
    return a + b


# Function to subtract two numbers
def subtract(a, b):
    return a - b


# Function to multiply two numbers
def multiply(a, b):
    return a * b


# Function to divide two numbers
def divide(a, b):
    return a / b


# This function decides which math operation to perform.
def calculate(a, b, op):

    if op == "+":
        return add(a, b)

    elif op == "-":
        return subtract(a, b)

    elif op == "*":
        return multiply(a, b)

    elif op == "/":
        try:
            return divide(a, b)
        except ZeroDivisionError:
            return "Error: Cannot divide by zero."

    else:
        return "Error: Invalid operation."


# Main program
try:
    first_number = float(input("Enter the first number: "))
    second_number = float(input("Enter the second number: "))

    operation = input("Enter an operation (+, -, *, /): ")

    result = calculate(first_number, second_number, operation)

    print("Result:", result)

except ValueError:
    print("Error: Please enter valid numbers.")
    