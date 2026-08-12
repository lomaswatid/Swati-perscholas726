# list_operations.py

# Create a list of integers
numbers = [42, 15, 8, 23, 4, 16]

# Print the original list
print("Original list:")
print(numbers)


# Use sorted() to create a sorted version
# This does NOT change the original list
sorted_numbers = sorted(numbers)

print("\nSorted list using sorted():")
print(sorted_numbers)

print("\nOriginal list is still:")
print(numbers)


# Use .sort() to sort the original list
numbers.sort()

print("\nList after using .sort():")
print(numbers)


# Add a new number to the list
numbers.append(30)

print("\nList after adding 30:")
print(numbers)


# Remove a number from the list
numbers.remove(15)

print("\nList after removing 15:")
print(numbers)


# Reverse the list
numbers.reverse()

print("\nReversed list:")
print(numbers)