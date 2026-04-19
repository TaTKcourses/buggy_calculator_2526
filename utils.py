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
    result = n
    while n > 1:
        result = result * (n - 1)
        n = n - 1
    return result
