import sys

def heapify(nums, n ,i):
    ## 对于前n个数据中，对以i为根的子树进行调整
    largest = i
    left = 2 * i + 1
    right = 2 * i + 2
    
    ## 然后看下调整哪个
    if left < n and nums[left] > nums[largest]:
        ## 更新largest
        largest = left

    if right < n and nums[right] > nums[largest]:
        ## 更新largest
        largest = right

    ## 最后判断是否要重新调整子树
    if largest != i:
        nums[i],nums[largest] = nums[largest],nums[i]
        heapify(nums, n, largest)


nums = list(map(int ,input().split()))
n = len(nums)

## 从第一个非叶子节点开始调整
fir = n // 2 - 1

for i in range(fir, -1, -1):
    heapify(nums, n, i)
    print(nums)

print('---------------')

## 然后将最大的数据移动到最后，重新调整大根堆，从而获取到数据
for i in range(n-1, -1, -1):
    nums[i],nums[0] = nums[0],nums[i]
    heapify(nums, i, 0)
    print(nums)





