import math
def quadratic(a, b, c):
    if a == 0:
        raise ValueError("a 不能为 0,这不是一元二次方程")
    discriminant = b**2 - 4*a*c
    if discriminant < 0:
        return "无解"
    elif discriminant == 0:
        x = -b / (2 * a)
        return (x, x)
    else:
        root1 = (-b + math.sqrt(discriminant)) / (2*a)
        root2 = (-b - math.sqrt(discriminant)) / (2*a)
        return (root1, root2)