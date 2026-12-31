# Leap year
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: checks if a year is leap.

year = int(input())

if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
    print("کبیسه است")
else:
    print("کبیسه نیست")
