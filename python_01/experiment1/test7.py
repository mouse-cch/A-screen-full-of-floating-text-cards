# 编写程序，输入一个包含若干整数的列表，输出到表中所有整数连乘的结果
from math import prod

my_list = list(map(int, input().split()))
reault = prod(my_list)
print(reault)