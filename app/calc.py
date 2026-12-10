"""Small calculator helpers used by the workflow test cases."""


def add(a, b):
    """Return the sum of a and b.

    Works for any operands that support the + operator, such as numbers or strings.
    """
    return a + b


def multiply(a, b):
    return a * b


def is_even(n):
    return n % 2 == 0


def average(numbers):
    if not numbers:
        return 0
    return sum(numbers) / len(numbers)
