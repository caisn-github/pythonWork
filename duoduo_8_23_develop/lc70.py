## lc70 爬楼梯
import sys

def step_n(n):
    ## 使用动态规划来做
    if n <= 1:
        return 1
    step = [0] * (n+1)
    step[1] = 1
    step[0] = 1 
    for i in range(2,n+1):
        step[i] = step[i-1] + step[i-2]
    
    print(step)
    return step[n]

n = int(input())
step_n(n)



