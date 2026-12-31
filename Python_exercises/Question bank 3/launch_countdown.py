# Quera Bank 3: Launch countdown
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: countdown, Beep every 3, then Go!.

n = int(input())

for i in range(n, 0, -1):
    if i % 3 == 0:
        print("Beep")
    else:
        print(i)
print("Go!")
