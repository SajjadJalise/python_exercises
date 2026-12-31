# Chess pieces
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: pieces to add/remove vs standard set.

standard = [1, 1, 2, 2, 2, 8]
current = list(map(int, input().split()))

diff = [s - c for s, c in zip(standard, current)]
print(*diff)
