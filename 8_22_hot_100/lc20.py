import sys

## lc20，判断括号是否有效
## 用哈希的方法更高效
def isTrue(s):
    st = []
    i = 0
    while i < len(s):
        if s[i] == '(' or s[i] == '[' or s[i] == '{':
            st.append(s[i])
        else:
            if len(st) == 0:
                return "false"
            val = st.pop()
            if s[i] == ')' and val != '(':
                return "false"
            elif s[i] == ']' and val != '[':
                return "false"
            elif s[i] == '}' and val != '{':
                return "false"
        i += 1
    if len(st) > 0:
        return "false"
    return "true"

def isTruehash(s):
    dic = {}
    dic["("] = ')'
    dic["["] = ']'
    dic["{"] = '}'
    st = []
    i = 0
    while i < len(s):
        if s[i] == '(' or s[i] == '[' or s[i] == '{':
            st.append(s[i])
        else:
            if len(st) == 0:
                return "false"
            val = st.pop()
            if s[i] != dic.get(val):
                return "false"
        i += 1
    if len(st) > 0:
        return "false"
    return "true"
        

if __name__ == '__main__':
    s = input()
    print(isTruehash(s))
