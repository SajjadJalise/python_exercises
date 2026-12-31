# Quera Bank 4: Lucky ticket
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: counts 6-digit tickets with equal half sums.

a = int(input())
b = int(input())

lucky_ticket = 0

for i in range(a, b+1):
    c = i//10**5  
    d = (i//10**4) % 10
    e = (i//10**3) % 10
    f = (i//10**2) % 10
    g = (i//10**1) % 10
    h = i % 10

    if (c+d+e) == (f+g+h):
        lucky_ticket +=1
    else:
        continue
print(lucky_ticket)
