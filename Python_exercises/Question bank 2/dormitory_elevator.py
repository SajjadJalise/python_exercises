# Quera Bank 2: Dormitory elevator
# First written: 8 Dey 1405 (29 Dec 2026) | What it does: capacity check: 8 people / 640 kg.

n = int(input())
w = int(input())

if n <= 8 and w <= 640:
    print("OK")
elif n > 8 and w <= 640:
    print("Too many people")
elif n <= 8 and w > 640:
    print("Too heavy to work")
else:
    print("No way i works")
