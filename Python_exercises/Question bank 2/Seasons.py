# Quera Bank 2: Seasons (Australia)
# First written: 7 Dey 1405 (28 Dec 2026) | What it does: season by month, southern hemisphere.

n = str(input())

if n in ("september", "october", "november"):
    print("spring")
elif n in ("december", "january", "february"):
    print("summer")
elif n in ("march", "april", "may"):
    print("autumn")
else:
    print("winter")
