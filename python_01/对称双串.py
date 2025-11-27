str = input()
charN = len(str)
countC = [0] * 26
for i in range(int(charN/2)):
    countC[ord(str[i]) - ord("a")] +=1
most1 = countC[0]
for i in range(1, 26):
    if countC[i] > most1:
        most1 = countC[i]

countC = [0] * 26
for i in range(int(charN/2),charN):
    countC[ord(str[i]) - ord("a")] +=1
most2 = countC[0]
for i in range(1, 26):
    if countC[i] > most2:
        most2 = countC[i]

print(charN - most1 - most2)