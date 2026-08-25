''' 
小结：树的构建是按层来的，所以树的构建采用queue，即使用from collections import deque 的做法，使用queue来完成队列的操作。
需要注意的是自定义结构的构建，即TreeNode的构建方式。

而对于遍历来说，树的所有遍历都可以用dps+栈的方式来完成。
其中中左右：访问中，将右孩子进栈，cur=cur.left；
而左右中，刚好反过来是中右左，所以可以参考前序遍历的方式来做: 访问中，将左孩子进栈，cur=cur.right
最后是左中右，左中右需要先将cur进栈，然后cur=cur.left，直到cur没有left了，cur为空了。再从栈中取出右孩子来遍历。

'''


import sys
from collections import deque
class TreeNode:
    def __init__(self, val , pos, left, right):
        self.val = val
        self.pos = pos
        self.left = left
        self.right = right
    
def create_tree(nums:list[int]):
    queue = deque() ## 用队列来实现构造
    if len(nums) == 0:
        return None
    root = TreeNode(nums[0], 0, None, None)
    queue.append(root)
    while len(queue) != 0:
        cur = queue.popleft() # 注意这里pop出来就是TreeNode类型
        left_pos = cur.pos * 2 + 1
        right_pos = cur.pos * 2 + 2
        left_Node = None
        right_Node = None
        if left_pos < len(nums):
            left_Node = TreeNode(nums[left_pos], left_pos, None, None)
        if right_pos < len(nums):
            right_Node = TreeNode(nums[right_pos], right_pos, None, None)
        cur.left = left_Node
        cur.right = right_Node
        if left_Node != None:
            queue.append(left_Node)
        if right_Node != None:
            queue.append(right_Node)
    return root

def dps_Tree(root:TreeNode):
    ## 使用dps的方式来遍历树, 这次以左中右的方式来进行遍历
    re = []
    stack = [] ## 使用栈的方式来做
    if root == None:
        return None 
    cur = root
    ## 使用cur来进行遍历
    ## 对于这个的遍历，是有两个停止条件的，一个是负责弹出栈，一个是负责一直往左节点进行探索
    while len(stack) !=0 or cur:
        while cur:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        re.append(cur.val)
        cur = cur.right

    return re

def dps_Tree2(root: TreeNode):
    ## 使用前序遍历来做
    stack = []
    re = []
    cur = root
    while len(stack)!= 0 or cur != None :
        while cur!= None:
            re.append(cur.val)
            stack.append(cur.right)
            cur = cur.left
        cur = stack.pop()
    return re

def dps_Tree3(root : TreeNode):
    ## 使用后序遍历的方法来做
    ## 因为后续遍历是左右根，不好处理，所以，是用根右左的方式进行遍历，最后再进行反转
    cur = root
    re = []
    stack = []

    while cur or stack:
        while cur:
            re.append(cur.val)
            if cur.left:
                stack.append(cur.left)
            cur = cur.right
        if stack:
            cur = stack.pop()
    re = re[::-1]
    return re



if __name__ == '__main__':
    nums = list(map(int, input().split()))
    l = ' '.join(map(str, nums))
    root = create_tree(nums)
    #re = dps_Tree(root) 
    #print(re)
    #re2 = dps_Tree2(root)
    #print(re2)
    re3= dps_Tree3(root)
    print(re3)





