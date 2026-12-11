import sys
## 对于最长回文子串的判断

def lc5(s):
    ## 使用动态规划看下最长回文子串怎么解决：
    n = len(s)
    dp = [[0] * n for _ in range(n)]
    
    ## 先进行初始化，和自己相等的一定等于自己
    for i in range(n):
        dp[i][i] = 1

    ## 然后对于相邻的数据继续进行初始化
    for i in range(n-1):
        ## 对于相邻的数据，i与i+1
        if s[i] == s[i+1]:
            dp[i][i+1] = 2 

    ## 接下来对于其他的情况，只需要看i和j是不是一致的就行
    for i in range(n):
        for j in range(i+2,n):
            ## 看下s[i] 和 s[j]是不是一致的，以及dp[i-1][j-1]是不是>0? 如果是>0的才需要进一步判断
            if dp[i+1][j-1] == 0:
                continue
            if dp[i+1][j-1] > 0 and s[i]==s[j]:
                print('sss')
                dp[i][j] = dp[i+1][j-1] + 2

    return dp



s = input()
dp = lc5(s)
print(dp)


