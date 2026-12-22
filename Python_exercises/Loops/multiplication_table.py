# program to print multiplication table of a number using while loop

n = int(input())

row = 1
cul = 1
while row <= n:
    while cul <= n:
        print(row * cul, end=" " )
        cul += 1
    print()
    row += 1
    cul = 1
