# Quera Bank 1-9: Pizza
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: pizzas needed and extra slices.

n = int(input())
k = int(input())

total_slices = n * k
pizzas = (total_slices + 7) // 8
extra_slices = (pizzas * 8) - total_slices

print(pizzas)
print(extra_slices)
