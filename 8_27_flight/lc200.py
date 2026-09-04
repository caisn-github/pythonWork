import sys
### 200.岛屿数量
grid = []
def turn_0(i, j):
    if i < 0 or i >= len(grid):
        return grid 
    if j < 0 or j >= len(grid[0]):
        return grid 
    if grid[i][j] == 1:
        grid[i][j] = 0
        turn_0( i+1,j)
        turn_0( i-1,j)
        turn_0( i,j-1)
        turn_0( i,j+1)


def island_num(grid):
    m = len(grid)
    n = len(grid[0])
    len_g = 0

    for i in range(m):
        for j in range(n):
            if grid[i][j] == 1:
                len_g += 1
                ## 然后找到上下左右的数字，将它置为0
                turn_0(i, j)
    print(grid)
    return len_g


if __name__ == '__main__':
    n = int(input())
    for _ in range(n):
        tmp = list(map(int, input().split(',')))
        grid.append(tmp)
    print(grid)
    len = island_num(grid)
    print(len)


