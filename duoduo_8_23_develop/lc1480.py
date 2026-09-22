import sys


def prefix_add(nums):
    ## 计算前缀和
    sum_n = [0] * len(nums)
    sum_n[0] = nums[0]
    for i in range(1,len(nums)):
        sum_n[i] = sum_n[i-1] + nums[i]
    return sum_n

nums = list(map(int, input().split()))
sum_n = prefix_add(nums)
print(sum_n)

