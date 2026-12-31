# Quera Loops: Factorial
# First written: 1 Dey 1405 (22 Dec 2026) | What it does: factorial with while loop.

num = int(input())  # take input from user

factorial = 1
i = 1
while i <= num:
    factorial *= i
    i += 1
print(factorial)
