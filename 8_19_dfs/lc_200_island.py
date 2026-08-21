import sys

def lc_200(gra:list[list[int]] , row, col, r, c):
    ### 使用dfs的做法来做200.岛屿数量的题目
    ### dfs与递归回溯的区别在于不需要回溯，而动态规划与递归的区别在于动态大问题的解答依赖小问题
    
    ## 使用r来表示横向移动，使用c来表示纵向移动
    if gra == None：
        return 

    if r >row or r < 0 or c >col or c<0:
        return 

    for r in range(rows):
        for c in range(col):
            if

    return 

if __name__ == '__main__':
    n = int(input())
    gra = []
    row = len(gra)
    col = len(gra[0])
    
    for _ in range(n):
        l = list(map(int, input().split()))
        gra.append(l)

    print(gra)
