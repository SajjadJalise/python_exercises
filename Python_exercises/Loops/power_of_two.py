# Power of two
# First written: 1 Dey 1405 (22 Dec 2026) | What it does: first power of 2 greater than n.

n = int(input())

power = 1
while power <= n:
    power *= 2
print(power)
