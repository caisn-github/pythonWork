import sys
from collections import deque

class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def build_tree(nums:list[int]):
    queue = deque() ## 用来构造树
    root = TreeNode(nums[0])
    queue.append(root)
    cur = root
    i = 0
    len_nums = len(nums)

    ## 然后按照bfs的方式来构造树
    while queue and i < len_nums:
        cur = queue.popleft() ## 先进先出
        i += 1
        if i < len_nums and nums[i] != 'null':
            cur.left = TreeNode(nums[i])
            queue.append(cur.left)
        i += 1
        if i < len_nums and nums[i] != 'null':
            cur.right = TreeNode(nums[i])
            queue.append(cur.right)
    return root  ## 这样子树就构建完毕了

def mid_sort(root: TreeNode):
    ## 按照中序遍历来遍历树
    stack = [] ## 使用list来模拟栈
    re = []
    if root == None:
        return re
    cur = root

    while cur or stack:
        while cur:
            print(cur.val)
            if cur:
                stack.append(cur)
            cur = cur.left

        ## 开始遍历
        if stack:
            cur = stack.pop()
            print(cur.val)
            re.append(cur.val)
            cur = cur.right

    return re


if __name__ == '__main__':
    ## 首先按照输入顺序开始创建树
    nums = list(input().split(',')) ## 因为输入的数据可能是null
    root = build_tree(nums)
    print(root)
    re = mid_sort(root)
    print(re)

