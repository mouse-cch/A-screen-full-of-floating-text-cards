#1.
list1 = [5,20,15,20,25,50,20]
list1 = [i for i in list1 if i!=20]
print(list1)

#2.
list2 = input("输入一个列表")
list2 = [int(i) for i in list2.split()]
print("输入想要删除的元素：")
deint = int(input())
list3 = [i for i in list2 if i!=deint]
print(list2)