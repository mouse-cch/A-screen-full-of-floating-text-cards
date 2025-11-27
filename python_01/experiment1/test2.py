#编写程序，输入两个集合setA和setB,分别输出它们的交集、并集和差集
setA = set(input("请输入集合setA（以空格分隔元素）： ").split())
setB = set(input("请输入集合setB（以空格分隔元素）： ").split())
print("交集：", setA & setB)
print("并集：", setA | setB)
print("差集（setA - setB）：", setA - setB)