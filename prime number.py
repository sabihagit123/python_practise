import math


def is_prime(number):
    """
    Checks if a given number is a prime number.

    Args:
        number: The integer to check.

    Returns:
        True if the number is prime, False otherwise.
    """
    # Numbers less than or equal to 1 are not prime
    if number <= 1:
        return False
    # 2 is the only even prime number
    if number == 2:
        return True
    # Exclude all other even numbers
    if number % 2 == 0:
        return False

    # Check for divisors from 3 up to the square root of the number, skipping even numbers
    limit = int(math.sqrt(number))
    for i in range(3, limit + 1, 2):
        if number % i == 0:
            return False

    return True


# --- Example Usage ---
user_input = input("Enter a number to check: ")
try:
    num = int(user_input)
    if is_prime(num):
        print(f"{num} is a prime number.")
    else:
        print(f"{num} is not a prime number.")
except ValueError:
    print("Invalid input. Please enter a valid integer.")