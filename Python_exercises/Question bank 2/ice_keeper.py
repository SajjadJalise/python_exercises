# Quera Bank 2: Ice keeper
# First written: 7 Dey 1405 (28 Dec 2026) | What it does: Ice/Water/Steam by temperature.

n = int(input())

if n < 0:
    print("Ice")
elif n > 100:
    print("Steam")
else:
    print("Water")
