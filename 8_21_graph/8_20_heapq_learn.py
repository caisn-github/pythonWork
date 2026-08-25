import sys
import heapq



if __name__ == '__main__':
    nums = list(map(int, input().split()))
    heapq.heapify(nums) ## 注意这里的返回值是none
    print(nums)
    print(heapq.nsmallest(3, nums))

    nums = list(map(int, input().split()))
    re = []
    for i in range(len(nums)):
        heapq.heappush(re, nums[i])
    print(re)
    print(heapq.nlargest(3, nums))

    re2 = []
    ## 接着来实现大根堆，大根堆的方法是把nums中所有的值取负
    nums = list(map(int, input().split()))
    for i in range(len(nums)):
        heapq.heappush(re2, -nums[i])
    re3 = heapq.nsmallest(3, re2) ## 取最大
    for i in range (len(re3)):
        re3[i] = -re3[i]
    print(re3)
    
