# this program countdown whith loops

n = int(input())

for i in range(n, 0, -1):
    if i % 3 == 0:
        print("Beep")
    else:
        print(i)
print("Go!")
