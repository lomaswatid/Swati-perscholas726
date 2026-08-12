# basic_functions.py

# This function greets the user.
# If no name is given, it prints a general greeting.
def greet_user(name=""):
    if name:
        print(f"Hello, {name}! Welcome!")
    else:
        print("Hello! Welcome!")


# This function adds two numbers and returns the result.
def add_two_numbers(a, b):
    return a + b


# This function checks whether a number is even.
# It returns True if even and False if odd.
def is_even(num):
    return num % 2 == 0


# Demonstrate greet_user()
greet_user("Shine")
greet_user()


# Demonstrate add_two_numbers()
sum_result = add_two_numbers(10, 5)
print("10 + 5 =", sum_result)


# Demonstrate is_even()
even_result = is_even(4)
odd_result = is_even(7)

print("4 is even:", even_result)
print("7 is even:", odd_result)
