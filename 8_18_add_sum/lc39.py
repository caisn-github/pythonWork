import sys

re = []

def lc_39(nums,x,now_sum, path, target):
    ## 这道题可以是先拿到所有的组合之后，然后看下哪个加起来是符合target的，即lc78的变体
    
    for i in range(x, len(nums)):
        path.append(nums[i])
#        print(path)
        now_sum += nums[i]
        if now_sum > target:
            path.pop()
            now_sum -= nums[i]
            return
        elif now_sum == target:
            re.append(path[:])
        lc_39(nums, i,now_sum, path, target)
        now_sum -= nums[i]
        path.pop()

    return

if __name__ == '__main__':
    nums = list(map(int, input().split()))
    target = int(input())
    path = []
    nums.sort()
    print(nums)
    lc_39(nums, 0, 0, path, target)
    print(re)
