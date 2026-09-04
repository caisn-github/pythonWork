### 拼多多的第三题，需要构建图来解决，是一个图+动态规划的问题
## 并且这还是一个二维的动态规划的问题
'''
从1号驿站赶到C号驿站，沿线共有C个驿站，E条双向土路，第i条路连接xi与yi，走过要消耗ai个油量，耗时wi，

车的载电量是B，出发的时候是满的，在一个驿站充一个电需要耗时sj

请计算从1到C号驿站的最短时间。如果无法到达，输出-1

第一行整数：
C,E,B
第二行整数：
s1,s2,..,sc
接下来的E行：
xi，yi,ai，wi

4 3 5
2 1 9 3
1 2 3 4
2 3 3 5
3 4 2 6
'''
INF = 10 ** 2  
def djs(edges,s,C,E,B):
    dist = [[INF] * (B+1) for _ in range(C+1)]
    ## 从自己到自己是0
    dist[1][B] = 0 ## 刚开始出发的时候是0
    print(dist)
    print(edges)

    for _ in range(2*E):
        ## 循环2E次，使得收敛
        ## 看dist[end][oil_e] 与 dist[start][oil_s] + w + (oil_e - (oil_s - a)) * s_s 之间的大小做比较
        # oil_s的取值在 (a,oil_e)， 而需要充电的时间则是： oil_e-(oild_s-a) 的取值*s_s 
        for x,y,a,w in edges:
            for oil_e in range(B+1): ## 到达e了之后可能剩下多少油量(要加上充油的量)
                min_s = INF
                max_oil = min(B, (int(a)+int(oil_e)))
                ## 使用动态规划，记录最小的值
                for oil_s in range(a,max_oil+1):
                    if oil_e >= oil_s-a:
                        tmp = dist[x][oil_s] + w + (oil_e-(oil_s -a))*s[y-1] ## 在终点加油
                        min_s = min(tmp, min_s)
                dist[y][oil_e] = min(min_s,dist[y][oil_e]) ## 更新dist[y][oil_e]
  #          print(dist)
    return dist
    


if __name__ == '__main__':
    C,E,B = map(int, input().split())
    s = list(map(int, input().split()))
    edges = []
    for _ in range(E):
        x,y,a,w = map(int, input().split())
        edges.append((x,y,a,w))
        edges.append((y,x,a,w))
    dist = djs(edges,s,C,E,B)
    print(dist)
    min_va = INF
    for i in range(C):
        if dist[C][i] < min_va:
            min_va = dist[C][i]
    print(min_va)
    ## 至此，整个图构建完毕
