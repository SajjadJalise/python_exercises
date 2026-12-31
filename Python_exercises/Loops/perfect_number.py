# Quera Loops: Perfect number
# First written: 6 Dey 1405 (27 Dec 2026) | What it does: YES if divisors sum to the number.

n = int(input())

sum = 0

for i in range(1, n):
    if n % i == 0:
        sum += i

if sum == n:
    print("YES")
else:
    print("NO")
