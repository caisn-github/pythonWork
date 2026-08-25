import sys
import heapq

if __name__ == '__main__':
    n = int(input())
    nums = list(map(int, input().split()))

    count1 = {} ## 使用count记录当前有多少个
    for i in range(n):
        count1[nums[i]] = count1.get(nums[i], 0) + 1
    ## 接下来，再用一个堆，来整理数据，这里暂时先用sort来做 
   # count1 = sorted(count, key=lambda k:k[1], reverse = True) ## 根据v来进行排序

    count = [[0]*2 for _ in range(len(count1))]
    i=0
    for k,v in count1.items():
        count[i][0] = k
        count[i][1] = v
        i+=1
    count = sorted(count, key=lambda k:k[1], reverse=True)

    ## 难怪这里是k[1], 是因为这里在排序的时候，已经变成了一个list了
    #print(count)

    re = [] ## 用来表示最后的排序顺序是什么
    re.append(count[0][0])
    count[0][1] -= 1 ## 取走一个

    ## 怎么来找到数据？最后要返回的是re
    for i in range(1, n):
    #    print(re)
        for j in range(len(count)):
            if count[j][0] == re[len(re)-1]:
                k = j+1
                while k<len(count) and count[k][1] == 0:
                    k+=1
                if k >= len(count):
                    print(-1)
                    break
                re.append(count[k][0])
                count[k][1] -= 1
                break
            else:
                re.append(count[j][0])
                count[j][1] -= 1 ## 尽量先取最多的数据
                break
                
    if len(re) < n:
        print(-1)
    print(re)
    

