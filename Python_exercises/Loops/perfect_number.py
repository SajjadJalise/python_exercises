# programe to check if a number is perfect number or not

n = int(input())

sum = 0

for i in range(1, n):
    if n % i == 0:
        sum += i

if sum == n:
    print("YES")
else:
    print("NO")