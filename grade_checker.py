# grade_checker.py

# Ask the user to enter a numeric grade
grade = float(input("Enter your numeric grade (0-100): "))


# Determine the letter grade
if grade >= 90:
    letter_grade = "A"

elif grade >= 80:
    letter_grade = "B"

elif grade >= 70:
    letter_grade = "C"

elif grade >= 60:
    letter_grade = "D"

else:
    letter_grade = "F"


# Print the letter grade
print("Your grade is:", letter_grade)


# Use a conditional expression to display a final message
message = "Congratulations, you passed!" if letter_grade in ["A", "B", "C"] else "Keep trying, you can improve!"

print(message)
