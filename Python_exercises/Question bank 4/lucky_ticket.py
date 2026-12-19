# Write a program that counts the number of lucky tickets in a given range. A lucky ticket is defined as a six-digit number where the sum of the first three digits equals the sum of the last three digits.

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
