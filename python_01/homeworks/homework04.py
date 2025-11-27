beginY = 1949
endY = 2088
nowY = beginY
while nowY <= endY:
    if(abs(nowY - 2019) % 12 == 0):
        print(nowY,end=" ")
    nowY = nowY + 1