# Horizontal or vertical line
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: checks line direction from two points.

x1, y1, x2, y2 = map(int, input().split())

if y1 == y2:
    print("Horizontal")
elif x1 == x2:
    print("Vertical")
else:
    print("Try again")
