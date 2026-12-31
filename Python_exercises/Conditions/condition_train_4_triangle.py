# Triangle type
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: checks if sides form a triangle and its type.

a = int(input())
b = int(input())
c = int(input())

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("مثلث متساوی‌الاضلاع")
    elif a == b or a == c or b == c:
        print("مثلث متساوی‌الساقین")
    else:
        print("مثلث مختلف‌الاضلاع")
else:
    print("مثلث تشکیل نمی‌شود")
