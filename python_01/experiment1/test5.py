#写程序，输入两个分别包含若干整数的列表lstA和IstB.输出一个字典，要求
# 使用列表lstA中的元素作为键，列表lstB中的元素作为值，并且最终字典中的元素数量
# 取决于lstA和lstB中元素最少的列表的数量
lstA = list(map(int, input().split()))
lstB = list(map(int, input().split()))

my_dict = {k:v for k,v in zip(lstA, lstB)}
print('生成的字典是：',my_dict)