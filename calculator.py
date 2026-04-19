def add(a, b):
    return a + b


def subtract(a, b):
    return a - b # hibás abs() függvény


def multiply(a, b): 
    return a * b # az a-t nem kell int-re erőszakolni


def divide(a, b):
    if a == 0 and b == 0:
        return "indeterminate" # 0/0 nem determinált
    elif b == 0:
        return  "undefined" # a/0 nem definiált
    return a / b
