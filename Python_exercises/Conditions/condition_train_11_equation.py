import math

def fmt(val):
    if abs(val) < 1e-9:
        val = 0.0
    return f"{val:.3f}"

a = float(input())
b = float(input())
c = float(input())

if a == 0:
    if b == 0:
        print("IMPOSSIBLE")
    else:
        print(fmt(-c / b))
else:
    delta = b**2 - 4*a*c
    if delta < 0:
        print("IMPOSSIBLE")
    elif delta == 0:
        print(fmt(-b / (2*a)))
    else:
        x1 = (-b - math.sqrt(delta)) / (2*a)
        x2 = (-b + math.sqrt(delta)) / (2*a)
        print(fmt(min(x1, x2)))
        print(fmt(max(x1, x2)))
