import sys

## 对于堆排序来说，一次heapify的过程就是调整开始的节点为i的子树的过程

def heapify(arr, n, i):
    ## 调整以i为根节点的子树的过程
    ## 从它的left和right开始去调整
    left = 2 * i + 1
    right = 2 * i + 2
    
    largest = i
    ## 然后看下哪个更加大，进行调整
    if left < n and arr[left] > arr[i]:
        ## 说明需要进行调整
        largest = left
        
    if right < n and arr[right] > arr[largest]:
        largest = right

    ## 只有在largest不是i的情况下才需要重新调整子树,并且此时需要调整的子树就是largest子树
    if largest != i:
        ## 重新调整子树
        arr[i],arr[largest] = arr[largest], arr[i]
        print(f'arr is {arr}')
        heapify(arr, n, largest) 


if __name__ == '__main__':
    arr = list(map(int, input().split())) 
    ## 从非叶子节点开始往上调整
    n = len(arr)
    min_i = n // 2 - 1
    for i in range(min_i, -1, -1):
        heapify(arr, n, i)
        print(arr)
        
    ## 每做完一次，将最大的数和最后一个进行交换
    for i in range(n-1, -1, -1):
        arr[i],arr[0] = arr[0],arr[i] ## 交换最大值
        heapify(arr, i, 0) ## 重新调整堆
        print(arr)



