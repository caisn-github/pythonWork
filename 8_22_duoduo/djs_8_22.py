## 这道题是多多送快递
import sys
from collections import defaultdict

def djs(edges,n,m): ## 实际上这个graph只是构建起来了，但没有用过啊！
    ## 每次找到一个最短的边，从1开始进行构建
    visited = [0] * (n+1)
    visited[1] = 1
    dis = [100000] * (n+1) ## 看第一个顶点到其他顶点的距离
    dis[1] = 0 ## 第一个顶点到它自己的长度是0

    for i in range(1 ,n+1):
        print(dis)
        if visited[i] == 0:
            continue
        for u,v,w in edges:
            print("visited:"+' '.join(map(str,visited)))
            if u==i:
                if dis[v] > dis[u] + w:
                    dis[v] = dis[u] + w
                    visited[v] = 1
    return dis

if __name__ == '__main__':
    n,m = map(int, input().split())
    #graph = defaultdict(list) ## 用graph来存储
    edges = []
    ## 首先，构建图

    for i in range(m):
        nums = list(map(int, input().split()))
        u= int(nums[0])
        v = int(nums[1])
        w = int(nums[2])
     #   graph[u].append((v,w))
        edges.append((u,v,w))

    edges = sorted(edges, key=lambda k:k[2], reverse=False) ## 将数据进行反
    dis = djs(edges, n,m)
    print(dis)
