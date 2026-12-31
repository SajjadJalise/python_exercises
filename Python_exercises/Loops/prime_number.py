# Quera Loops: Prime numbers
# First written: 6 Dey 1405 (27 Dec 2026) | What it does: primes between a and b.

a = int(input())
b = int(input())

if a > b:
    a, b = b, a
for num in range(a, b + 1):
    if num > 1:
        for i in range(2, num):
            if num % i == 0:
                break
        else:
            print(num)
