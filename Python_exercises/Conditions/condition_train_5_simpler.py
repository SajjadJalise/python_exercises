# Four numbers statistics
# First written: 28 Azar 1405 (19 Dec 2026) | What it does: prints sum, average, product, max, min.

nums = [int(input()) for _ in range(4)]

s = sum(nums)
avg = s / 4
prod = nums[0] * nums[1] * nums[2] * nums[3]
mx = max(nums)
mn = min(nums)

print(f"Sum : {s:.6f}")
print(f"Average : {avg:.6f}")
print(f"Product : {prod:.6f}")
print(f"MAX : {mx:.6f}")
print(f"MIN : {mn:.6f}")
