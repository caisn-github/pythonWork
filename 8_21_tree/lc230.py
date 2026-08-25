import sys
from collections import deque

class TreeNode:
    def __init__(self, val, left=None, right=None): ## 没有传进来的话，就默认是None
        self.val = val
        self.left = left
        self.right = right


def create_Tree(nums):
    queue = deque() ## 使用队列来进行遍历
    if len(nums) == 0 or nums[0] == '#':
        return None
    i=0
    root = TreeNode(nums[0])
    queue.append(root)
    while queue:
        cur = queue.popleft() ## 先进先出
        i += 1 ## 先看左孩子，非常巧合，左孩子就是 i+=1, 右孩子就是再+=1，非常巧合
        if i < len(nums) and nums[i] != '#':
            left_node = TreeNode(nums[i])
            cur.left = left_node
            queue.append(cur.left)
        i += 1 ## 再看右孩子。这种每次+1的写法就是层次遍历的本质 
        if i < len(nums) and nums[i] != '#':
            right_node = TreeNode(nums[i])
            cur.right = right_node
            queue.append(cur.right)
    return root
    
def bfs_tree(root: TreeNode):
    cur = root
    queue = deque()
    queue.append(cur)
    while queue:
        cur = queue.popleft()
        print(cur.val)
        if cur.left:
            queue.append(cur.left)
        if cur.right:
            queue.append(cur.right)

def sort_k(root:TreeNode, k:int):
    ## 再接着按照中序遍历的方法，访问第k个数据
    if root == None:
        return None
    stack = []
    cur = root
    i = 0
    while cur or stack:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop() ##可以开始访问了
    #    print(cur.val)
        i += 1
        if i == k:
            return cur.val
        cur = cur.right
        

if __name__ == '__main__':
    nums = input()
    k = int(input())
    nums = nums[1:-1]
    nums = nums.split(',')
    print(nums)
    root = create_Tree(nums)
    print('create success!')
#    bfs_tree(root)
    re = sort_k(root, k)
    print(re)
