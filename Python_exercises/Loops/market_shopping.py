# Market shopping
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: price of chosen item x count.

choice = int(input())
count = int(input())

prices = {1: 20000, 2: 10000, 3: 5000}

if choice in prices:
    print(prices[choice] * count)
else:
    print("Invalid Choice")
