## 拼多多9-6第二题，
## 盲盒免费配对数，注意是两个盲盒的配对，没有更多的盲盒，问的是盲盒的价值之和需要满足的倍数
## 非常好的一道题，这是一个特别有巧思的题目。
import sys

n,k = map(int, input().split())
nums = list(map(int, input().split()))

## 之后要问的是是否盲盒拼起来是k的倍数。

## 思路，建立K个桶，分别存储x%k之后的数，刚好用来建立哈希桶。
## 那么i和 k-i 之间的就是可以配对的

k_x = [0] * (k) ## 用来作为哈希映射的

for x in nums:
    i = int(x%k)
    print(f'x:{x},i:{i}')
    k_x[i] += 1

print(f'k_x:{k_x}')
re = 0

## 计算所有的数
tmp = k_x[0]
re += int ((tmp) * (tmp-1) /2)
for i in range(1,int(k/2)+1):
    tmp = k_x[i] * k_x[k-i]
    print(f'tmp:{tmp},i:{i},k-i:{k-i}')
    re += tmp
print(re)

