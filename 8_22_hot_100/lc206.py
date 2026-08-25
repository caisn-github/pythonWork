## 这是一个反转链表的题目
import sys

class ListNode:
    def __init__(self,val,next=None):
        self.val = val
        self.next = next

def reverse_list(head:ListNode):
    if head == None:
        return
    quick = head
    slow = None
    while quick.next:
        tmp = quick.next
        quick.next = slow
        slow = quick
        quick = tmp
    quick.next = slow
    return quick 

if __name__ == '__main__':
    nums = list(map(int, input().split()))

    head = ListNode(nums[0])
    cur = head
    ## 构造链表
    for i in range(1,len(nums)):
        cur.next = ListNode(nums[i])
        cur = cur.next
        
    re = reverse_list(head)
    cur = re
    while cur:
        print(cur.val)
        cur = cur.next



