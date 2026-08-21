import sys

def lc_167(nums: list[int], target:int):
    ## 考察两数之和
    ## 这个使用两个指针来找
    left = 0
    right = len(nums) - 1
    re = []
    while(left < right):
        if nums[left] + nums[right] == target:
            re.append(left+1)
            re.append(right+1)
            return re
        elif nums[left] + nums[right] > target:
            right -= 1
        else:
            left +=1 
            

if __name__ == '__main__':
    nums = list(map(int, input().split()))
    target = int(input())
