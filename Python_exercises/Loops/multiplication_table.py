# Multiplication table
# First written: 1 Dey 1405 (22 Dec 2026) | What it does: n x n table with while loops.

n = int(input())

row = 1
cul = 1
while row <= n:
    while cul <= n:
        print(row * cul, end=" " )
        cul += 1
    print()
    row += 1
    cul = 1
