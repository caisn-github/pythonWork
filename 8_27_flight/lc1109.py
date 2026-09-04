import sys

if __name__ == '__main__':
    m,n = map(int, input().split())
    bookings = []
    
    for _ in range(m):
        first,last,seat = map(int, input().split())
        bookings.append((first,last,seat))

    diff = [0] * (2*n) ## 放大一点空间，以免越界
    for first,last,seat in bookings:
        ## 使用差分进行计算
        diff[first] += seat
        diff[last+1] -= seat

    ## 然后将数据回滚回来, diff[i] = booking[i] - booking[i-1] 
    ## booking[i] = diff[i] + booking[i-1]
    nums = [0] * (n+1)
    for i in range(1,n+1):
        nums[i] = diff[i] + nums[i-1]

    nums = nums[1:n+1]
    print(nums)


