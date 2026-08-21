import sys

re = []
def lc_78(nums:list[int], path:list[int],x):
    ## 给出nums的互不相同的子集
    ## 为什么这道题不用DP？因为没有子问题的重叠，每个解就是单独的解。
    ## 这道题如果画出来，就知道是求全排列中的所有的子节点：非叶子节点+叶子节点, 当然，还要注意剪枝，剪枝就需要使用sort先遍历了
    for i in range(x + 1,len(nums)):
       path.append(nums[i])
       re.append(path[:])
#       print(path)
       lc_78(nums,path,i)
       used[i] = 0
       path.pop()

    return



if __name__ == '__main__':
    nums = list(map(int, input().split()))
    used = [0] * len(nums)
    path = []
    lc_78(nums, path ,-1)
    print(re)
#    target = int(input())
