def factorial_for_loop(n):
    if n < 0:
        return "Factorial not defined for negative numbers"
    elif n == 0:
        return 1
    else:
        factorial = 1
        for i in range(1, n + 1):
            factorial *= i
        return factorial

# Example Usage:
number = 1500
result = factorial_for_loop(number)
print(f"The factorial of {number} is {result}.")

