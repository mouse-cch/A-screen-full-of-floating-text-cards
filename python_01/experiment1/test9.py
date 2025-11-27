# 9.编写程序，输入一个字符串，输出其中出现次数最多的字符及其出现的次数。要求使用字典
s = input("请输入一个字符串： ")
char_count = {}
for char in s:
    char_count[char] = char_count.get(char, 0) + 1
    
max_char = max(char_count, key=char_count.get)
max_count = char_count[max_char]
print(f"出现最多的字符是 '{max_char}'，出现次数为 {max_count}")