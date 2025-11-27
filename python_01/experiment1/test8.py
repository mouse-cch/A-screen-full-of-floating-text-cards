# 8.编写程序，输入包含若干集合的列表，输出这些集合的并集。要求使用reduce()函数和lambda表达式完成。
from functools import reduce

n = int(input("请输入集合数量："))
my_list = [set(map(int, input().split())) for _ in range(n)]
result = reduce(lambda x,y:x|y,my_list)
print(result)