## 滑动窗口

def str_no_repeat(s:list):
    ## 这个是用来解决LC003无重复字符的最长子串的
    if len(s) == 0:
        return 0

    set_s = set() ## 用集合来判断现在的滑动窗口中是否有重复的元素
    left = right = 0
    max_len = 0

    for right in range(len(s)):
        if s[right] not in set_s:
            set_s.add(s[right])
        else : # 移动left指针，将重复的剪掉
            if len(set_s) > max_len:
                max_len = len(set_s) # 这是这一段重复的能达到的最大值

            while left < right:
                ## 要删除到直到left的这个元素和right的这个元素是一致的
                
                if s[left] == s[right]:
                    left += 1 ## 删除到这里就可以了
                    break
                else:
                    ## 还要继续删除
                    set_s.remove(s[left])
                    left += 1
    
    ## 形成一段滑动窗口，假设前面的不是重复的，就让right继续走，否则就让left往前走到没有重复的部分。
    if len(set_s) > max_len:
        max_len = len(set_s) # 这是这一段重复的能达到的最大值


    return max_len

import sys
if __name__ == '__main__':
    str_1= input()
    str_1 = list(str_1)
    max_len = str_no_repeat(str_1)
    print(max_len)
