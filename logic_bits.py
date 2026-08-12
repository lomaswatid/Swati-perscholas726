# logic_bits.py

# -----------------------------
# Logical Operators
# -----------------------------

# Ask the user to enter two boolean values using 1 or 0
first_input = int(input("Enter first boolean value (1 for True, 0 for False): "))
second_input = int(input("Enter second boolean value (1 for True, 0 for False): "))

# Convert the numbers to Boolean values
first_bool = bool(first_input)
second_bool = bool(second_input)

print("\nLogical Operator Results:")

# AND is True only when both values are True
print("AND:", first_bool and second_bool)

# OR is True when at least one value is True
print("OR:", first_bool or second_bool)

# NOT reverses a Boolean value
print("NOT first value:", not first_bool)
print("NOT second value:", not second_bool)


# -----------------------------
# Bitwise Operators
# -----------------------------

a = 5
b = 3

print("\nBitwise Operator Results:")

# Display the original numbers in binary
print("5 in binary:", bin(a))
print("3 in binary:", bin(b))

# Bitwise AND
print("5 & 3 =", bin(a & b))

# Bitwise OR
print("5 | 3 =", bin(a | b))

# Bitwise XOR
print("5 ^ 3 =", bin(a ^ b))

# Bitwise NOT
print("~5 =", bin(~a))

# Left shift
print("5 << 1 =", bin(a << 1))

# Right shift
print("5 >> 1 =", bin(a >> 1))
