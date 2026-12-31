# Market multi shopping
# First written: 1 Dey 1405 (22 Dec 2026) | What it does: repeated items total price.

total_price = 0
prices = {1: 20000, 2: 10000, 3: 5000}
while True:
    choice = int(input())
    count = int(input())
    y_n = int(input())  # 1 for yes, 0 for no
    if choice in prices:
        total_price += prices[choice] * count
    else:
        print("Invalid Choice")
    if y_n == 0:
        break

print(total_price)
