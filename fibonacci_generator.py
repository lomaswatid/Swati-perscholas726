def gen_fibonacci(n):
    a = 0
    b = 1

    for i in range(n):
        yield a
        a, b = b, a + b


# Test the generator
n = 10

for number in gen_fibonacci(n):
    print("Fibonacci number:", number)
    