number = 10
while True:
    yournumber = int(input("请输入你的数字："))
    if yournumber == number:
        print("你答对了！")
        break
    elif yournumber < number:
        print("小了！")
    elif yournumber > number:
        print("大了！")