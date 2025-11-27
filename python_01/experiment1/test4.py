#编写程序，输入一个包含若干整数的列表，输出一个新列表，要求新列表中只包含原列表中的偶数
input_list = list(map(int,input("以空格为分界输入列表：").split()))
new_list = [i for i in input_list if i%2!=0]
print(new_list)