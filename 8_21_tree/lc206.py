import sys

class listNode:
    def __init__(self,val,next=None):
        self.val = val
        self.next = next

def create_Node(nums):
    if len(nums) == 0:
        return None
    head = listNode(nums[0])
    cur = head
    for i in range(1,len(nums)):
        cur.next = listNode(nums[i])
        cur = cur.next
    return head

def reverse_list(head:listNode):
    cur = head
    stack = []
    while cur:
        stack.append(cur)
        cur = cur.next
    ## 重新构造
    head = stack.pop()
    cur = head
    while stack:
        cur.next = stack.pop()
        cur = cur.next
    cur.next = None ##将最后一个的next去除，避免形成环
    return head

if __name__ == '__main__':
    nums = input()
    nums = nums.strip() ## 去除空格
    nums = nums[1:-1] ## 去除'['和']'
    nums = nums.split(',')
    print(nums)
    head = create_Node(nums)
    head = reverse_list(head)
    cur = head
    while cur:
        print(cur.val)
        cur = cur.next

