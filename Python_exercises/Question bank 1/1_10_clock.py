# Quera Bank 1-10: Clock
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: minutes to day/hour/minute.

m = int(input())

day = (m//1440) + 1
print(day)
hour = (m // 60) - ((day-1) * 24)
print(hour)
min = (m - (((day-1) * 1440) + (hour * 60)))
print(min)
