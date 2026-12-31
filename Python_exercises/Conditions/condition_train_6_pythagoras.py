# Pythagoras / right triangle
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: checks a^2+b^2=c^2 in any order.

a = int(input())
b = int(input())
c = int(input())

if a**2 + b**2 == c**2 or a**2 + c**2 == b**2 or b**2 + c**2 == a**2:
    print("YES")
else:
    print("NO")
