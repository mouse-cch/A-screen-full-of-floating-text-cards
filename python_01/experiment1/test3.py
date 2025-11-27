#编写程序，输入一个自然数，输出它的二进制、八进制，十六进制表示形式
num = int(input("请输入一个自然数： "))
print("二进制：", bin(num))
print("八进制：", oct(num))
print("十六进制：", hex(num))