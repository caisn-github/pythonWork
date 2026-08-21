import sys

if __name__ == '__main__':
    s = input()
    count = {}
    ## 统计字符串中每个字符出现的次数，所以用字典的方式来做
    for i in range(len(s)):
        count[s[i]] = count.get(s[i],0) + 1 
    ## count,get(s[i],0)的意思是，把s[i]在count中的次数给我，如果没有的话，那就给我一个0
    print(count)

    ## 使用比较笨的方法来写的话则是这样:
    for i in range(len(s)):
        if count[s[i]] != 0:
            count[s[i]] += 1
        else :
            count[s[i]] = 0
    print(count)

    
