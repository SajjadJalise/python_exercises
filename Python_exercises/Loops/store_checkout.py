# Store checkout
# First written: 1 Dey 1405 (22 Dec 2026) | What it does: total, 10% discount over 100000, change.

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

if total_price > 100000:
    total_price = total_price - (total_price // 10)  # 10% discount
print(total_price)

payed_price = int(input())

if payed_price >= total_price:
    print(payed_price - total_price)
else:
    print("Insufficient Payment")
