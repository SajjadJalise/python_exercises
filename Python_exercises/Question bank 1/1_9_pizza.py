n = int(input())
k = int(input())

total_slices = n * k
pizzas = (total_slices + 7) // 8
extra_slices = (pizzas * 8) - total_slices

print(pizzas)
print(extra_slices)
