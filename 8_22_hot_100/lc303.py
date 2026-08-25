import sys

if __name__ == '__main__':
    nums = list(map(int ,input().split(',')))
    sums = [0] * len(nums)

    for i in range(len(nums)):
        sums[i] = sum(nums[:i+1])
    print(sums)

    n = int(input())
    re = []
    for i in range(n):
        l,r = map(int, input().split(','))
    
        if l == 0:
            re.append(sums[r])
        else:
            re.append(sums[r] - sums[l-1])
    print(re)

