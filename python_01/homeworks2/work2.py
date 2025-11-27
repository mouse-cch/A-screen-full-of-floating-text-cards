s = input("请输入字符串：")
left = 0
charin = {}
max_str = ""
max_len = 0
for right in range(len(s)):
    c = s[right]
    if c in charin and charin[c] >= left:
        left = charin[c]+1
    charin[c] = right+1
    current_len = right-left+1
    current_str = s[left:right+1]
    if current_len > max_len:
        max_len = current_len
        max_str = current_str
print(max_str)