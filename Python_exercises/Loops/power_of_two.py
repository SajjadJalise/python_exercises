# A program that reads a number n and finds the first power of 2 that is greater than n.

n = int(input())

power = 1
while power <= n:
    power *= 2
print(power)
