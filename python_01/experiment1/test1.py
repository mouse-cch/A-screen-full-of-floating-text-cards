#编写程序，输入任意大的自然数，输出各位数字之和
input_num = input("Enter a number: ")
output_sum = sum(eval(n) for n in input_num)
print(output_sum)
print('------------------------------------------------')

