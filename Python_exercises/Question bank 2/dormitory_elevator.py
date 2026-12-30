# program to check dormitory elevator capacity.

n = int(input())
w = int(input())

if n <= 8 and w <= 640:
    print("OK")
elif n > 8 and w <= 640:
    print("Too many people")
elif n <= 8 and w > 640:
    print("Too heavy to work")
else:
    print("No way i works")
