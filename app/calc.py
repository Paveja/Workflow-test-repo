"""Small calculator helpers used by the workflow test cases."""


def add(a, b):
    """Return the sum of two numbers.

    Args:
        a: The first addend.
        b: The second addend.

    Returns:
        The result of ``a + b``.
    """
    return a + b


def multiply(a, b):
    return a * b


def is_even(n):
    return n % 2 == 0


def average(numbers):
    # KNOWN BUG (on purpose): an empty list raises ZeroDivisionError.
    # Expected behaviour is to return 0. The Developer agent is asked to fix this
    # in the "run tests > fix > rerun tests" workflows (test cases 32 and 35).
    return sum(numbers) / len(numbers)
