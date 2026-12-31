# Quera Loops: Troublesome divisors
# First written: 6 Dey 1405 (27 Dec 2026) | What it does: count and sum of divisors up to n.

n = int(input())
count = 0
total = 0

for i in range(1, n + 1):
    for j in range(1, i + 1):
        if i % j == 0:
            count += 1
            total += j

print(count, total)
