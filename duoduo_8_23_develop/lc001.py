import sys

nums = list(map(int, input().split()))
target = int(input())

nums = sorted(nums, key = lambda k:k, reverse=False)
print(nums)
## 排好序了之后，就可以使用指针来做了


left = 0
right = len(nums) -1
flag = False
while left < right:
    if nums[left] + nums[right] > target:
        right -= 1
    elif nums[left] + nums[right] < target:
        left -=1
    elif nums[left] + nums[right] == target:
        flag = True
        break

if flag:
    print(f"[{nums[left]},{nums[right]}]")
else:
    print(f"[-1]")
