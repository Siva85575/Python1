
def fibonacci(n):
    if n <= 0:
        return "Invalid input"
    elif n == 1:
        return 0
    elif n == 2:
        return 1
    else:
        x, y = 0, 1
        for _ in range(2, n):
            x, y = y, x + y
        return b


n = int(input("Enter the position (n): "))

print(f"The {n}th Fibonacci number is:", fibonacci(n))
