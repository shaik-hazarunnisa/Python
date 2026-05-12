lst = ["hello", "world"]
k = 2
ch = "r"

word = lst[k - 1]
position = word.find(ch)

if position != -1:
    print("Position:", position + 1)
else:
    print("Character not found")