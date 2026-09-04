import sys
from collections import deque

class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def create_tree(nums):
    queue = deque()
    root = TreeNode(nums[0]) 
    cur = root
    queue.append(cur)
    i=0
    len_n = len(nums)

    while queue:
        cur = queue.popleft()
        i+=1
        if i <= len_n and cur.val != 'null':
            cur.left = TreeNode(nums[i])
            queue.append(cur.left)
        i+=1
        if i <= len_n and cur.val != 'null':
            cur.right = TreeNode(nums[i])
            queue.append(cur.right)
    return root

def knife_sort(root):
    cur = root
    ## 按照层次进行遍历，并在一层的时候，将数据进行倒叙，然后放到re里面
    queue = deque() 
    re = [] ## 用来存放答案
    queue.append(cur)

    ## 层次遍历的时候，怎么知道到第几层了呢？需要记录当前层有多少个数据
    deep = 0
    while queue:
        len_que = len(queue) ## 用来记录当前层有多少个节点
        deep+=1
        i = 0
        tmp = []
        while i < len_que:
            ## 取出孩子节点
            cur = queue.popleft()
            tmp.append(cur.val)
            if cur.left:
                queue.append(cur.left)
            if cur.right:
                queue.append(cur.right)
            i+=1
        if deep % 2 == 0:
            tmp = tmp[::-1]
        re.append(tmp.copy())
    return re


if __name__ == '__main__':
    nums = list(map(str, input().split(',')))
    root = create_tree(nums)
    re = knife_sort(root)
    print(re)
