import sys

def bag01(n:int, w:int, weight:list[int], value:list[int]):
    dp = [[0] * (w+1) for _ in range(n+1)]
    for i in range(1, n+1):
        for j in range(1,w+1):
            dp[i][j] = max(dp[i-1][j], dp[i-1][j-weight[i]]+value[i])
    
    

if __name__ == '__main__':
    n,w = map(int,input().split())
    ## 然后将n件物品拿进来。注意动态规划的问题是不需要进行递归的
