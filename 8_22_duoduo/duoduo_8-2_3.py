## 这个题是用来解决多多送快递的，即使用了dist来作为二维的记录情况
import sys
from collections import defaultdict

INF = 10**9
def duoduo(edges, n, m):
    dict = [[INF] * 2 for _ in range(m+1)] 
    dict[1][0] = 0 ## 从自己到自己是0
    dict[1][1] = 0 ## 假设整轮都不使用免费边
    
    for _ in range(2*m):
        ## 后面肯定会收敛
        for start,end,w in edges:
            if dict[end][0] > dict[start][0] + w:
                dict[end][0] = dict[start][0] + w
            if dict[end][1] > dict[start][0]:
                dict[end][1] = dict[start][0]
            if dict[end][1] > dict[start][1] + w:
                dict[end][1] = dict[start][1] + w
    return dict

if __name__ == '__main__':
    n,m = map(int, input().split())
   
    edges = []
    for _ in range(m):
        nums = list(map(int, input().split()))
        u=int(nums[0])
        v=int(nums[1])
        w=int(nums[2])
        edges.append((u,v,w))

    edges = sorted(edges, key=lambda k:k[2], reverse=False)
    dict = duoduo(edges, n, m)
    print(dict)
    return dict[n][1]

