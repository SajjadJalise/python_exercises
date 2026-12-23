# proram to print "+" for fibonacci string and "-" for others in length n.

n = int(input())

fib = "0"
a, b = 0, 1
while len(fib) < n:
    fib += str(b)
    a, b = b, a + b
print(fib)