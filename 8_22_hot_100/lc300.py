import sys

if __name__ == '__main__':
    nums = list(map(int, input().split(',')))
    dp = [1] * len(nums)
    for i in range(1,len(nums)):
        max_l = -1
        for j in range(i-1, -1, -1):
            print('nums[i]:'+str(nums[i])+" ,nums[j]:"+str(nums[j]))
            ## 往回找，找到最大的
            if nums[i] > nums[j]:
                max_l = max(max_l, dp[j]+1)
        dp[i] = max(max_l,1)
        print(dp)
    #return dp[len(nums) - 1]
    print(dp)
    max_val = dp[0] 
    for val in dp:
        if max_val < val:
            max_val = val 
    #return max_val
        

