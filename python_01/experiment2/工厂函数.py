def create_calculator(op,value):
    def calculator(x):
        if op == '+':
            return x + value
        elif op == '-':
            return x - value
        elif op == '*':
            return x * value
        elif op == '/':
            return x / value
        else:
            raise TypeError(f"运算符号错误")
    return calculator
add5 = create_calculator('+',5)
mul3 = create_calculator('*',3)
sub2 = create_calculator('-',2)
div4 = create_calculator('/',4)
print(add5(10))
print(mul3(10))
print(sub2(10))
print(div4(10))