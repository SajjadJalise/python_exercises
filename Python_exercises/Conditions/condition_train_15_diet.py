label = input().strip()

r = label.count('R')
y = label.count('Y')
g = label.count('G')

if r >= 3 or (r >= 2 and y >= 2) or g == 0:
    print("nakhor lite")
else:
    print("rahat baash")
