nums = input("Введіть межі діапазону: ").split()

if len(nums) >= 2:
    first, last = int(nums[0]), int(nums[1])
else:
    first = int(nums[0])
    last = int(input("Введіть кінець діапазону: "))

step_val = 1 if first <= last else -1

print(*range(first, last + step_val, step_val))
