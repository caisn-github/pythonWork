import sys
from collections import defaultdict ## 用来构建图

## 那么之后，怎么访问图呢？假设问从城市1到城市N的最小总运费

def djs(graph, edges, m):
    ## 从顶点1开始遍历，每次找到最短的边
    visited = [0] * (m+1) ## 表示哪些点已经被访问了
    short = [1000000] * (m+1) ## 表示从顶点1到其他顶点的最短距离，如果最后是-1就表示不可达
    
    short[1] = 0 ## 自己到自己的距离是0
    visited[1] = 1 ## 自己到自己假设已经访问过了
    
    for point in range(m):
        for i in range(len(edges)):
        ## 找到最短的边，假设出发顶点在visited中，那么就说明，可以加进来
            start = int(edges[i][0])
            end = int(edges[i][1])
            w = int(edges[i][2]) 
            if visited[start] == 1:
                if short[start] + w < short[end]:
            ## 假设终点还没加进来，那么就加一下
                    short[end] = short[start] + w
                    visited[end] = 1
#            print(short)
    return short
    

if __name__ == '__main__':
    m,n = map(int,input().split())
    graph = defaultdict(list)
    edges = []
    for _ in range(n):
        es = input().split()
        graph[int(es[0])].append((int(es[1]),int(es[2]))) ## 这样子构造不对，因为如果有相同的点，就被覆盖掉了
        edges.append((int(es[0]), int(es[1]), int(es[2])))
    print(edges)
    ## 这样就构建完毕了
#    graph = sorted(graph.items(), key=lambda x:x[1][0], reverse=False)
    edges = sorted(edges, key=lambda x:x[2], reverse=False)
    print(edges)
    print(graph)
    shorted = djs(graph, edges, m)
    print(shorted)
    print(shorted[m])


