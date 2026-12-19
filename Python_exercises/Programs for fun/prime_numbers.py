n = int(input("n را وارد کن: "))

primes = []
for num in range(2, n):
    is_prime = True
    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break
    if is_prime:
        primes.append(num)

print(primes)