# tuples_dicts.py

# Create a tuple containing all twelve months
months = (
    "January", "February", "March", "April",
    "May", "June", "July", "August",
    "September", "October", "November", "December"
)

# Print the first and last month
print("First month:", months[0])
print("Last month:", months[-1])


# Demonstrate that tuples cannot be changed
try:
    months[0] = "NewMonth"
except TypeError as error:
    print("Tuples are immutable, error:", error)


# Create a dictionary of students and grades
students = {
    "Alice": 90,
    "John": 85,
    "Sarah": 88
}

# Add a new student
students["Michael"] = 92

print("\nAll students after adding Michael:")

for name, grade in students.items():
    print(f"{name}: {grade}")


# Update an existing student's grade
students["John"] = 95

print("\nUpdated grade:")
print("John:", students["John"])


# Print all students and grades
print("\nStudent Grades:")

for name, grade in students.items():
    print(f"{name}: {grade}")
    