# program to count and sum divisors until a number n

n = int(input())
count = 0
total = 0

for i in range(1, n + 1):
    for j in range(1, i + 1):
        if i % j == 0:
            count += 1
            total += j

print(count, total)
