# programe to chek temp and says the water shape.

n = int(input())

if n < 0:
    print("Ice")
elif n > 100:
    print("Steam")
else:
    print("Water")