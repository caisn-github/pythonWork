import sys

if __name__ == '__main__':
    s = input()
    quick = 0
    slow = 0
    max_s = set()
    max_len = 0

    while quick<len(s) and slow<len(s):
        val = s[quick]
        if val not in max_s:
            max_s.add(val)
            print(max_s)
            quick+=1
        else:
            ## 如果有一样的，就要启动慢指针了
            while slow < len(s) and s[slow] != val :
                max_s.remove(s[slow])
                slow+=1
            slow += 1 ## 直到不一样
            print(max_s)
            if max_len < len(max_s):
                max_len = len(max_s)
            quick += 1

    print(max_len)


