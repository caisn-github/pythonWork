import sys

if __name__ == '__main__':
    nums = list(map(int, input().split(',')))
    s = [0] * len(nums) ## 用来记录前缀和
    s[0] = nums[0]
    for i in range(1, len(nums)):
        if s[i-1] + nums[i] > nums[i]:
            s[i] = s[i-1] + nums[i]
        else:
            s[i] = nums[i]
    print(s)
    val = max(s)
    print(val)
