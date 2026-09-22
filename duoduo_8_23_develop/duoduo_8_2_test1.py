## 多多8.2的题目，问怎么进行平衡队伍的计算
'''
这道题的思路是：
    因为求的是区间段的平衡序列，于是转换为了区间和，
    使用区间前缀和，来求解区间段之间的值。
    在区间的这个段之间，如果left和right的值是相同的，即前缀和的值相同，那么就是相同的，那么就更新区间的长度。
    注意要使用的是r到l-1,因为要让[l,r]这个区间的值是保持一致的。
    
'''

import sys

def s_diff(n,s):
    diff = [0] * (n+1)
    ## 给'A'赋值1，给'B'赋值-1，计算前缀和。之后方便用来计算区间和。
    for i in range(1,n+1):
        if s[i-1] == 'A':
            diff[i] = diff[i-1] + 1
        elif s[i-1] == 'B':
            diff[i] = diff[i-1] - 1
    return diff

def max_balance(n,diff):
    ## 之后计算最大的连续区间的平衡队伍
    max_len = -1
    i = 0
    while i < n:
        ## 迭代n次，达到稳定值
        left = i 
        right = n
        while left < right:
            if diff[right] == diff[left]:
                max_len = max(max_len, right-left) ## 更新max_len的值
            right -= 1
        i+=1
    return max_len 


n = int(input())
s = input() ## 这样直接以字符串数组输入进来
diff = s_diff(n, s)
print(diff)
max_len = max_balance(n, diff)
print(max_len)
