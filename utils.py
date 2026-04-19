def is_even(n):
    """
    Tests whether the input is an even number
    :param n:
    :return:
    """
    return n % 2 == 0


def factorial(n):
    """
    calulates n!
    :param n:
    :return:
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    
    result = 1
    while n > 0:
        result = result * n
        n = n - 1
    return result
