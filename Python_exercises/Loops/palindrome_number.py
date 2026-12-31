# Quera Loops: Palindrome number
# First written: 6 Dey 1405 (27 Dec 2026) | What it does: YES if number reads same reversed.

n = int(input())

temp = n
rev = 0
while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10


if rev == n:
    print("YES")
else:
    print("NO")
