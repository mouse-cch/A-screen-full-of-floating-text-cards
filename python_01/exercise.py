# a = "str ing"
# print(a.split(" "))
# print(tuple(a.split(" ")))
# print("-----------------------------")
# b = a.split(" ")
# print("".join(b))
# print(" ".join(b))
# print("--------------------------")
# c = tuple(a.split(" "))
# print("".join(c))
# d = "".join(c)
# print(type(d)


# list1 = list2 = list3 = [1,2,3,'ace','python']
# list1 = list0
# list1.append(100)
# print(list1)


# list2 = list0
# list2[2] = 100
# print(list2)


# # list3 = list0
# del list3[1]
# print(list3)


# def add(a,b):
#     if(a==b):
#         return a
#     else:
#         return a + add(a+1,b)
# print(add(1,100))


# scores = [78, 69, 53, 97, 88, 31, 74, 92]
# he_ge = 0
# for i in scores:
#     if i >= 60:
#         he_ge += 1
# print(he_ge / len(scores))


# dict1 = {"a":1,"b":2,"c":3}
# dict2 = {}
# for i in dict1:
#     dict2[dict1[i]] = i
# print(dict2)


# def my_max (xulie):
#     if type(xulie) == dict:
#         xulie = list(xulie.values())
#     elif type(xulie) != list:
#         xulie = list(xulie)
#     maxn = xulie[0]
#     for x in xulie:
#         if maxn < x:
#             maxn = x
#     return maxn
# print(my_max([-7,-12,-1,-9]))
# print(my_max("abcdpzasdz"))
# print(my_max({'小明':90, '张三': 76, '路飞':30, '小花': 98}))


# def sumhalf(list1):
#     sum1 = 0
#     for i in range(N // 2):
#         sum1 += list1[i]
#     return sum1
#
# def quan(n):
#     if n == N:
#         Form.append(sumhalf(form2))
#     else:
#         for i in form1:
#             if i not in form2:
#                 form2.append(i)
#                 quan(n + 1)
#                 form2.remove(i)
#
# N = int(input())
# l = 0
# sum1 = 0
# form1 = []
# form2 = []
# Form = []
#
# while l < N:
#     form1.append(map(int, input().split()))
#     l += 1
#
# for i in form1:
#     sum1 += i
#
# quan(0)
#
# for i in Form:
#     if i == sum1 // 2:
#         print("Yes")
#         break
# else:
#     print("No")


import random
i = random.randint(1,10)