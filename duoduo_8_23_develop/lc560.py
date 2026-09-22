import sys

## 这道题是560.求和为K的子数组的题目o
## 前缀和对于求解区间和非常有效


## 首先计算前缀和，接着再计算连续子区间
def prefix_add(nums):
    sum_n = [0] * (len(nums) +1 )
    sum_n[1] = nums[0]
    for i in range(2, len(nums)+1):
        sum_n[i] = sum_n[i-1] + nums[i-1]
    return sum_n

def k_len(sum_n , k) :
    ## 接着计算相减之后是k的个数
    max_n = 0
    i=0
    while i < len(sum_n):
        left = i
        right = len(sum_n) - 1
        ## 计算有多少个
        while left < right:
            if sum_n[right] - sum_n[left] == k:
                max_n += 1
            right -= 1
        i+=1
    return max_n


nums = list(map(int ,input().split()))
k = int(input())
sum_n = prefix_add(nums)
print(sum_n)
max_n = k_len(sum_n, k )
print(max_n)



