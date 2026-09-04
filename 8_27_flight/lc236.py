import sys
from collections import deque

class TreeNode:
    def __init__(self, val, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

def create_tree(nums):
    root = TreeNode(int(nums[0]))
    cur = root
    queue = deque()
    queue.append(cur)
    i = 0 
    num_len = len(nums)
    while queue:
        cur = queue.popleft()
        i += 1
        if i == len(nums) :
            break
        if nums[i] != 'null':
            cur.left = TreeNode(int(nums[i]))
            queue.append(cur.left)
        i+=1
        if i == len(nums) :
            break
        if nums[i] != 'null':
            cur.right = TreeNode(int(nums[i]))
            queue.append(cur.right)
    return root

def find_fa(root:TreeNode,p:int, q:int):
    ## 使用后续遍历来做，即：左右中的方式来做, 但是一般情况下，使用中左右之后再进行弹出，来得出顺序。
    ## 寻找最近公共祖先 
    ## 使用后序遍历来做，在第一个找到了之后，找到另一个，接着找到第一个从stackpop出来的值就行了
    ## 先写后序遍历
    stack = []
    cur = root
    stack.append((cur, 0))
    re = []
    find_len = 0
    while stack:
        cur,state = stack.pop()
        if find_len == 2: ## 这就是公共的祖先
            print(re)
            print('on start, find_len=2,cur='+str(cur.val))
            return cur
        if state==2 and find_len==1 : ## 这个元素就是公共祖先
            if cur.val == q or cur.val == p:
                print(re)
                print('on start, find_len=2,cur='+str(cur.val))
                return cur

        while cur:
            if state==0:
                stack.append((cur, 1))
                cur = cur.left
                state = 0
            elif state==1:
                stack.append((cur,2))
                cur = cur.right
                state=0
            elif state==2:
                ## 判读是不是p或者q
                re.append(cur.val)
                if cur.val == q or cur.val == p:
                    if find_len == 0:
                        find_len = 1
                        print('find_len=1,cur='+str(cur.val))
                    elif find_len == 1:
                        print('find_len=2,cur='+str(cur.val))
                        find_len = 2
                cur = None
    print(re)
    return None 

def post_tree(root:TreeNode):
    stack = [] ## 后续遍历
    cur = root
    stack.append((cur,0)) ## 用元组(cur, state)来进行表示，state是0就表示是
    re = []
    while stack:
        cur,state = stack.pop()
        while cur:
            if state == 0:
            ## 说明之前没有访问过，那么先标记为访问了一次
                stack.append((cur,1))
                print('state=0, cur='+str(cur.val))
                cur = cur.left
                state = 0 ## 注意需要更新state的值，不然就会被之前的覆盖
            elif state == 1:
                stack.append((cur,2))
                print('state=1, cur='+str(cur.val))
                cur = cur.right
                state = 0 ## 给right进行初始化, 注意需要更新state的值，不然就会被之前的覆盖
            elif state == 2:
               re.append(cur.val) 
               print('state=2, cur='+str(cur.val))
               cur = None
               break

    return re





if __name__ == '__main__':
    nums = list(map(str, input().split(',')))
    root = create_tree(nums)
    p,q = map(int, input().split())
    cur = find_fa(root, p ,q)
    if cur!=None:
        print(cur.val)

