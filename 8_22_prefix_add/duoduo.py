import sys

## 假设输入的是ABAB，问最多多少可以达到平衡

if __name__ == '__main__':
    s = input()
    re = [0] * (len(s)+1)

    
    for i in range(1, len(s)+1):
        if s[i-1] == 'A':
            re[i] = re[i-1] + 1
        else :
            re[i] = re[i-1] - 1

    print(re)

