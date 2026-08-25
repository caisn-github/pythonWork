## lc25反转k个一组链表

import sys

class ListNode:
    def __init__(self, val, next=None):
        self.next = next
        self.val = val

def reverseK(head:ListNode, k):
    old_end = None
    new_end = head
    new_start = head
    flag = 0

    while new_start:
        for _ in range(1,k):
            if new_start.next:
                new_start = new_start.next ## 不够n个数据了
            else: 
                ## 要将之后的数据拉回来
                if flag == 1:
                    old_end.next = new_end 
                return head
    ## 然后开始第一轮的翻转
        slow = None ##每次都要从None开始
        quick = new_end ## 因为要反转，所以quick开始其实是从之后的最后一个元素来读
        tmp = None ## 记录下一次的位置
        flag = 1

        for _ in range(k):
            tmp = quick.next
            quick.next = slow
            slow = quick
            quick = tmp
        ## 完成一次反转
    ## 第一次翻转完成
        if old_end == None:
        ## 说明是第一次反转
            print('first:'+str(new_start.val)+','+str(new_end.val))
            head = new_start
            old_end = new_end ## 更新old_end的位置，之后要用old_end来连接数据:old_end = new_start
            ## 打印看看
            re = []
            pr = new_start
            while pr:
                re.append(pr.val)
                pr = pr.next
            print('new is:'+ ''.join(map(str, re)))
            print('head is'+ str(head.val))
        else:
            print('then:'+str(new_start.val)+','+str(new_end.val))
            old_end.next = new_start
            old_end = new_end ## 更新位置
            ## 打印看看
            re = []
            pr = new_start
            while pr:
                re.append(pr.val)
                pr = pr.next
            print('new is:'+ ''.join(map(str, re)))

        if tmp == None: ##遍历完成了:
            return head
        print('tmp is:'+str(tmp.val))
        new_end = tmp ## 更新new_end的位置和newstart的位置
        new_start = new_end

    return head 

if __name__ == '__main__':
    nums = list(map(int, input().split()))
    k = int(input())
    head = ListNode(nums[0])
    cur = head
    for i in range(1,len(nums)):
        cur.next = ListNode(nums[i])
        cur = cur.next

    new_head = reverseK(head, k)
    cur = new_head
    re = []
    while cur:
        re.append(cur.val)
        cur = cur.next
    print(re)
        
