import sys

data = sys.stdin.read().split()
x = float(data[0])
h = int(data[1])

cost = 5000 + x * 2000

if h >= 22 or h <= 6:
    cost *= 1.5

print(cost)
