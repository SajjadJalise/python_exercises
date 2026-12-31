# Seconds to time
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: converts seconds to h/m/s.

n = int(input())

h = n//3600
m = (n % 3600)//60
s = n % 60
print(h)
print(m)
print(s)
