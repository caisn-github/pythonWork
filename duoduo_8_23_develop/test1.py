# 这是多多的跑道平整度优化
import sys

## 问跑道平整度的
## 首先这是一道区间之间需要每个数进行操作的，所以使用差分方程来做
## 那么怎么知道要计算多少次呢？从min开始来做，首先以最小的min=1，一共可以操作4次，那么假设为5，之后再进行递减
def max_tilt(nums, n, m, k, max_t):
    ## 假设可以达到max_t的平整度，然后再进行计算
    t = 0
    diff = [0] * n * 2 ## 构造差分方程
    for i in range(n):
        t += diff[i]
        if nums[i] + t < max_t:
            ## 那么要从这个区间开始加上max_t - nums[i], 在区间i,i+k这个区间内
           add_len = max_t - nums[i]
           m -= add_len ## 更新剩余操作的次数
           if m < 0:
               ## 说明更新次数已经用完了
               return False
           diff[i] += add_len
           diff[i+k] -= add_len ##更新差分方程的区间
        print(f"diff:{diff}")
    return True 


n,m,k = map(int ,input().split())
nums = list(map(int, input().split()))
print(f"n={n},m={m},k={k}")
print(nums)
val = min(nums) ## 找到最小的
max_t = val+m

while True:
    flag = max_tilt(nums, n, m, k, max_t)
    if flag:
        break
    max_t -= 1

print(max_t)
print(val+max_t)



