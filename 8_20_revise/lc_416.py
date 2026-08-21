import sys

## 使用背包的方法来做，但是需要注意倒序遍历的问题，以保证不会重复选到一个数字。

if __name__ == '__main__':
    nums = list(map(int, input().split()))
    v = bool(lc416(nums))
    print(v)

