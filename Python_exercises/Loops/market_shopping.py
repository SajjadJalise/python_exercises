# program to calculate the total price of items based on user choice and quantity

choice = int(input())
count = int(input())

prices = {1: 20000, 2: 10000, 3: 5000}

if choice in prices:
    print(prices[choice] * count)
else:
    print("Invalid Choice")
