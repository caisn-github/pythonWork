import sys
class Solution:

    def permute(self, nums: list[int]) -> list[list[int]]:
        re = []
        path = []
        used = [0] * len(nums)
        def lc46(path:list[int],nums:list[int],used:list[int]):
            if len(path) == len(nums):
                print(re)
                re.append(path.copy())

    ## 如果是其他情况
            for x in range(len(nums)):
                if used[x] == 1:
                    continue
                path.append(nums[x])
                print(path)
                used[x] = 1
                lc46(path, nums ,used)
                path.pop()
                used[x] = 0

        lc46(path, nums, used)
        return re

## 这个是用来解决全排列的问题的
if __name__ == '__main__':
     nums = list(map(int, input().split()))
     re = Solution().permute(nums) ## Solution这里记得加括号
     print(re)
