# Program to print hourglass pattern

n = int(input())

# for upside
for i in range(n):
    print(" " * i + "*" * (2 * (n - i) - 1))

#for downside
for i in range(n - 2, -1, -1):
    print(" " * i + "*" * (2 * (n - i) - 1))
