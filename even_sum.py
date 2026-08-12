# even_sum.py


# FOR LOOP VERSION

even_sum_for = 0

# Go through numbers 1 through 50
for number in range(1, 51):

    # Check if the number is even
    if number % 2 == 0:
        even_sum_for += number


print("The sum of even numbers from 1 to 50 is", even_sum_for)


# WHILE LOOP VERSION

even_sum_while = 0
number = 1

while number <= 50:

    # Check if the number is even
    if number % 2 == 0:
        even_sum_while += number

    # Move to the next number
    number += 1


print("The sum of even numbers from 1 to 50 is", even_sum_while)


# Compare the two results
if even_sum_for == even_sum_while:
    print("Both loop versions produce the same result.")


# Comment:
# Both loops produce the same result.
# I find the for loop clearer because it requires fewer lines of code.
