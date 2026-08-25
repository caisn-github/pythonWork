import sys
import heapq
from collections import deque 

## 这题是对前K个高频元素维护，怎么做呢？先记录每个元素出现了几次，再用堆来找到前k个元素

if __name__ == '__main__':
    nums = list(map(int, input().split()))
    k = int(input())
    
    count = {} 
    for i in range(len(nums)):
        count[nums[i]] = count.get(nums[i], 0) + 1
    print(count)

    ## 假设按照sort来排序
    count = sorted(count.items(), key = lambda item:item[1], reverse=True)
    print(count)
    i = 0 
    re = []
    for val in count:
        if i == k:
            print(re)
        re.append(val[0])
        i+=1



'''
    ## 再接着，构建堆
    re = [] 
    for key,value in count.items():
        heapq.heappush(re, (value, key))
    re = heapq.nlargest(k, re)
    print(re)
    re2 = []
    for  value in re:
        re2.append(value[1])
    print(re2)
    
'''  
