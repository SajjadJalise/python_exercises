# Diet label
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: nakhor lite / rahat baash from R/Y/G counts.

label = input().strip()

r = label.count('R')
y = label.count('Y')
g = label.count('G')

if r >= 3 or (r >= 2 and y >= 2) or g == 0:
    print("nakhor lite")
else:
    print("rahat baash")
