# 编写程序，输入一个包含若干整数的列表，输出新列表、要求新列表中的所有元素来自于输入的列表，并且降序排列
my_list = list(map(int, input().split()))
new_list = sorted(my_list, reverse=True)
print(new_list)