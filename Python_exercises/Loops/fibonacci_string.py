# Quera Loops: Fibonacci string
# First written: 2 Dey 1405 (23 Dec 2026) | What it does: + at Fibonacci positions, - elsewhere.

n = int(input())

fib = []
a, b = 0, 1
while b <= n:
    fib.append(b)
    a, b = b, a + b

for i in range(1, n + 1):
    print("+" if i in fib else "-", end="")
