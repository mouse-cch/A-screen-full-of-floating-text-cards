money = int(input("请输入您的金额\n"))
while True:
    if money < 0 or money > 10000:
        money = int(input("输入错误，请重新输入：\n"))
    else:
        print("请取走您的现金：", money)
        break