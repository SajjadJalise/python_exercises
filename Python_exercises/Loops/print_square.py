# program to print visual square of a number that has holes inside using while loop
n = int(input())

row = 1
while row <= n:
    col = 1
    while col <= n:
        if row == 1 or row == n or col == 1 or col == n:
            print("*", end="")
        else:
            print(" ", end="")
        col += 1
    print()
    row += 1