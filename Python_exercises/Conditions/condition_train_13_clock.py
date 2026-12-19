a, b = map(int, input().split())

real_h = (12 - a) % 12
real_m = (60 - b) % 60

print(f"{real_h:02d}:{real_m:02d}")
