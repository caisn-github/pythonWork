class Node:
    def __init__(self):
        self.edges = []
    
class Edge:
    def __init__(self, v1, v2, w):
        self.to1 = v1
        self.to2 = v2
        self.length = w


INF = 10**9
if __name__ == "__main__":
    n,m = input().split()
    n = int(n)
    # [n, 2, n, 2]
    graph_array = [[Node() for _ in range(2)] for _ in range(n)]

    dijkstra_array = [[INF for _ in range(2)] for _ in range(n)]

    m = int(m)
    for i in range(m):
        u,v,w = input().split()
        u = int(u)-1
        v = int(v)-1
        w = int(w)
        graph_array[u][0].edges.append(Edge(v, 0, w))
        graph_array[u][0].edges.append(Edge(v, 1, 0))
        graph_array[u][1].edges.append(Edge(v, 1, w))

    dijkstra_array[0][0] = 0
    dijkstra_array[0][1] = 0

    heap = [(0, 0)]
    while heap:
        node_from = heap[0]
        heap = heap[1:]
        # 枚举出向边
        for edge in graph_array[node_from[0]][node_from[1]].edges:
            node_to = (edge.to1, edge.to2)
            # 对于每一个出向边，做松弛操作
            if dijkstra_array[node_to[0]][node_to[1]] > dijkstra_array[node_from[0]][node_from[1]] + edge.length:
                dijkstra_array[node_to[0]][node_to[1]] = dijkstra_array[node_from[0]][node_from[1]] + edge.length
                heap.append(node_to)
    print(dijkstra_array[n-1][1])

