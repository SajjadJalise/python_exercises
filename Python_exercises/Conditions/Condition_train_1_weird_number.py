# Weird number (conditions)
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: prints Weird/Not Weird by number range.

n = int(input())

if n % 2 != 0:
    print("Weird")
elif 2 <= n <= 5:
    print("Not Weird")
elif 6 <= n <= 20:
    print("Weird")
else:
    print("Not Weird")
