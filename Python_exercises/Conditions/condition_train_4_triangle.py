a = int(input())
b = int(input())
c = int(input())

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("مثلث متساوی‌الاضلاع")
    elif a == b or a == c or b == c:
        print("مثلث متساوی‌الساقین")
    else:
        print("مثلث مختلف‌الاضلاع")
else:
    print("مثلث تشکیل نمی‌شود")
