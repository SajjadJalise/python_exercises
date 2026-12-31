# Quera Loops: Barareh chickpea team
# First written: 6 Dey 1405 (27 Dec 2026) | What it does: total cost by overlapping eating times.

a, b, c = map(int, input().split())

# Read entry and exit times for the three people
intervals = []
for _ in range(3):
    start, end = map(int, input().split())
    intervals.append((start, end))

total_cost = 0

# Iterate minute by minute from 1 to 100
for t in range(1, 101):
    count = 0
    for start, end in intervals:
        if start <= t < end:
            count += 1
            
    if count == 1:
        total_cost += 1 * a
    elif count == 2:
        total_cost += 2 * b
    elif count == 3:
        total_cost += 3 * c

print(total_cost)
