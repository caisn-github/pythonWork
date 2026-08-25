import sys

## 首先用字典来进行遍历

if __name__ == '__main__':
    nums = list(map(int, input().split()))
    k = int(input())
    count = {}
    for i in range(len(nums)):
        count[nums[i]] = count.get(nums[i], 0) + 1
    print(count)

    count = sorted(count.items(), key=lambda k:k[1], reverse=True)
    i=0
    re = []
    while i<k:
        re.append(count[i][0])
        i+=1
    print(re)
