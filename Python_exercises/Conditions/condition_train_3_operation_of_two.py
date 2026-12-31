# Operation of two numbers
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: adds or multiplies two numbers by operator.

a = int(input())
op = input().strip()
b = int(input())

if op == '+':
    print(a + b)
else:
    print(a * b)
