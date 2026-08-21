import sys

def lc_3(s):
    left = -1
    right = 0
    set1 = set()
    max_len = 0
    while (left < right and right < len(s)):
        if s[right] not in set1:
            set1.add(s[right])
            right += 1
            print(set1)
        else :
            if max_len < len(set1):
                max_len = len(set1)
            left += 1
            while left < right and s[left] in set1:
                set1.remove(s[left])
                left += 1   
            right+=1
            print(set1)

    if max_len < len(set1):
        max_len = len(set1)
    return max_len

if __name__ == '__main__':
    s = input()
    print(s)
    max_len = lc_3(s)
    print(max_len)
