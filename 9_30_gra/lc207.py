import sys

## 题目是207.课程表


def canFinish(edges, course):
    ## 找到前置条件为0的课程，然后将对应的e--
    print(f'edges: {edges}')
    print(f'course: {course}')
    n = len(course)
    if_do = False
    for i in range(n):
        if course[i] == 0:
            if_do = False
            course[i] -= 1 ## 置为-1，表示已处理
            for s,e in edges:
                if s == i:
                    if_do = True
                    course[e] -= 1
#                    edges.del((s,e)) ## 删除这条边, 不确定这个list.删除函数的名字
            if if_do == False:
                break
    print(course)
    for i in range(n):
        if course[i] > 0:
            return False
    return True



num = int(input()) ## 这个是一共需要选修的课程
num_e = int(input())
edges = []
course = [0] * (num) ## 用来统计哪个是0


## 然后对于一个课程表的问题，也就是图的拓扑排序
for _ in range(num_e):
   s,e = map(int, input().split()) 
   edges.append((s,e)) 
   course[e] += 1 ## 说明需要先完成前面的n个课程

print(canFinish(edges, course))

   


