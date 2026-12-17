def mul(x, y = 1, *args):
    result = x * y
    for arg in args:
        result *= arg
    return result


