# program to factorial of a number using while loop

num = int(input())  # take input from user

factorial = 1
i = 1
while i <= num:
    factorial *= i
    i += 1
print(factorial)