def is_even(n):
    """
    Tests whether the input is an even number
    :param n:
    :return:
    """
    return n % 2 == 0

print(is_even(2))


def factorial(n):
    """
    calulates n!
    :param n:
    :return:
    """
    result = 1
    while n > 0:
        result = result * n
        n = n - 1
    return result

print(factorial(5))