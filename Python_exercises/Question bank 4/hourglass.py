# Quera Bank 4: Hourglass
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: prints hourglass star pattern.

n = int(input())

# for upside
for i in range(n):
    print(" " * i + "*" * (2 * (n - i) - 1))

#for downside
for i in range(n - 2, -1, -1):
    print(" " * i + "*" * (2 * (n - i) - 1))
