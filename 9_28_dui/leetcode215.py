import sys

## 找到数组中的第K个最大的元素

def heapify(nums, n, i): 
    ## n表示的是对前n个数进行排序，i表示对以i为根的子树进行堆整理
    left = 2 * i + 1
    right = 2 * i + 2
    larg = i
    if left < n and nums[left] > nums[larg]:
        larg = left
    if right < n and nums[right] > nums[larg]:
        larg = right
    if larg != i:
        ## 说明要调整堆
        nums[i],nums[larg] = nums[larg],nums[i]
        heapify(nums, n, larg)


nums = list(map(int, input().split()))
k = int(input())

## 先初步调整大根堆
## 先找到第一个非叶子节点
n = len(nums)
mid = n // 2 - 1

for i in range(mid, -1, -1):
    ## 从下到上调整堆
    heapify(nums, n, i)
    print(nums)


## 再进行k次的取最大根
for i in range(n-1, n-k-1, -1):
    nums[i],nums[0] = nums[0], nums[i] ## 这样就可以把最大值放出去了
    heapify(nums, i, 0) ## 注意看，和前面的大根堆的初步建立不是一个数值
    print(f'nums: {nums} , nums[k]: {nums[i]}')


