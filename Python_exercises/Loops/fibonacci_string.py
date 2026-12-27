# proram to print "+" for fibonacci string and "-" for others in length n.

n = int(input())

fib = []
a, b = 0, 1
while b <= n:
    fib.append(b)
    a, b = b, a + b

for i in range(1, n + 1):
    print("+" if i in fib else "-", end="")
