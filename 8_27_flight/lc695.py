import sys

grid = []
def turn_0(i,j,tmp_s):
    if i < 0 or i >= len(grid):
        return tmp_s
    if j <0 or j >= len(grid[0]):
        return tmp_s
    if grid[i][j] == 0:
        return tmp_s
    ## 那么gird[i][j] == 1
    tmp_s += 1
    grid[i][j] = 0
    tmp = turn_0(i-1, j,tmp_s)
    tmp_s = turn_0(i+1, j,tmp)
    tmp = turn_0(i, j-1,tmp_s)
    tmp_s = turn_0(i, j+1, tmp)
    print('tmp_s ='+str(tmp_s))
    return tmp_s


def island_s(grid):
    ## 找到岛屿的最大面积
    n = len(grid)
    m = len(grid[0])
    max_s = 0
    for i in range(n):
        for j in range(m):
            if grid[i][j] == 1:
                tmp_s = turn_0(i,j,0)
                print('tmp_s2='+str(tmp_s))
                if max_s < tmp_s:
                    print('max_s ='+str(max_s))
                    max_s = tmp_s
    return max_s

if __name__ == '__main__':
    ## 先输入grid，然后由岛屿数量做
    n = int(input())
    for _ in range(n):
        tmp = list(map(int, input().split(',')))
        grid.append(tmp)
    max_s = island_s(grid)
    print(max_s)

