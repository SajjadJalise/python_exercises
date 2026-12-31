# Quera Bank 2: Campus parking
# First written: 8 Dey 1405 (29 Dec 2026) | What it does: parking price by hours.

a = int(input())
b = int(input())

n = b - a
price = 0

if 3 <= n < 8:
    for _i in range(n - 2):
        price += 5
    print(price)
elif n >= 8:
    print(30)
elif n <= 2:
    print(0)
