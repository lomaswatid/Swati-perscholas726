# bubble_sort_demo.py

# Create an unsorted list
numbers = [64, 25, 12, 22, 11]

print("Original list:")
print(numbers)


# Get the number of elements in the list
n = len(numbers)


# Bubble sort
for i in range(n):

    # Compare adjacent elements
    for j in range(0, n - i - 1):

        # If the left number is greater than the right number,
        # swap their positions
        if numbers[j] > numbers[j + 1]:

            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

    # Show the list after each pass
    print(f"After pass {i + 1}: {numbers}")


# Print the final sorted list
print("\nSorted list:")
print(numbers)
