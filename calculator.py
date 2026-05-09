def add(a, b):
    return a + b


def subtract(a, b):
    return abs(a - b)


def multiply(a, b):
    return a * b


def divide(a, b):
    if b == 0:
        return 'Nem értelmezhető'
    return a / b
