num = int(input("输入一个数："))
for i in range(2,num):
    if num % i == 0:
        print("不是素数！")
        break
else:
    print("是素数！")