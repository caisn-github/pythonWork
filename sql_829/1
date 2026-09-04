1.查询订单中金额>100的订单，按金额降序进行排序
select * from order_table where amount > 100 
order by amount desc 
## 其中的desc是降序排序的意思

2.最经典的sql语句：
select 字段 sum(字段) as avg_age
from employees
where 条件
group by 字段
Having 条件

## 注意Having是另一个子句，是分组后的过滤器，
where 是分组之前过滤原始数据行；
having是在分组之后过滤分组结果。
那么为什么要有having呢？因为where无法使用聚合函数，但having是可以使用聚合函数的。

## 注意，WHERE是用来过滤行的，而Having是用来过滤组的。

3. 怎么嵌套表中表：
select 字段
from (
        select 字段 as aaaab from 表 where .. group by 字段 having 聚合函数(字段)+条件
        ) as tmp
where aaab 条件。
这样就是一个嵌套的表中表了


4.SQL的执行顺序：
FROM -> WHERE -> GROUPBY -> HAVING(仅一次) -> SELECT -> ORDER BY 


5. 
select * from websites
where name like '_oogle' 
## 找到所有的 ‘oogle’的客户



































