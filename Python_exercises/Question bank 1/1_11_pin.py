# Quera Bank 1-11: PIN
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: digit sum and reversed number.

n = int(input())

a = n // 100
b = (n - a * 100) // 10
c = n - (a * 100 + b * 10)
print(a + b + c)

if c == 0 and b == 0:
    print(f"{a}")
elif c == 0:
    print(f"{b}{a}")
else:
    print(f"{c}{b}{a}")
