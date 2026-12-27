# program to check if a number is palindrome or not

n = int(input())

temp = n
rev = 0
while temp > 0:
    digit = temp % 10
    rev = rev * 10 + digit
    temp //= 10


if rev == n:
    print("YES")
else:
    print("NO")
