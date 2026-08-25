import sys

if __name__ == '__main__':
    nums = list(map(int, input().split()))

    sums = [0] * len(nums)
    small = nums[0]

    for i in range(len(sums)):
        if small < nums[i]:
            ## 那么就更新sums
            sums[i] = nums[i] - small
            continue
        else:
            small = nums[i]
            ## 此时的sums[i] 就是0, 所以就不用更新了
    print(max(sums))
        
