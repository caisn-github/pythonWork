## 这是一道反转链表的题目
import sys

class ListNode:
    def __init__(self, val, next=None):
        self.val = val
        self.next = next

def create_List(nums):
    ## 构造链表
    head = ListNode(nums[0])
    cur = head
    for i in range(1,len(nums)):
        cur.next = ListNode(nums[i])
        cur = cur.next
    return head ## 这样子链表就构造完毕了

def reverseList(head):
    ## 对链表进行反转操作：
    if head == None or head.next==None:
        return head

    prev = head
    cur = head.next
    prev.next = None ## 注意要奖prev这个最开始的指向置空
    while cur:
        tmp = cur.next
        cur.next = prev
        prev = cur
        cur = tmp ## 进行一次反转
    head = prev 
    print(f"head={head.val}")
    print(f"head.next={head.next.val}")
    
    return head



def visitList(head):
    cur = head
    while cur:
        print(cur.val)
        cur = cur.next


nums = list(map(int ,input().split())) # 输入数组
head = create_List(nums)
visitList(head)
head = reverseList(head)
visitList(head)

## 
