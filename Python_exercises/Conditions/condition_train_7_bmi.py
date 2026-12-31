# BMI
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: calculates BMI and category.

weight = int(input())
height = float(input())

bmi = weight / (height ** 2)
print(f"{bmi:.2f}")

if bmi < 18.5:
    print("Underweight")
elif bmi < 25:
    print("Normal")
elif bmi < 30:
    print("Overweight")
else:
    print("Obese")
