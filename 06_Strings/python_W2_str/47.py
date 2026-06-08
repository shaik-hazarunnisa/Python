lst = ["hellohello", "world", "testtesttest"]

result = []

for word in lst:
    for i in range(1, len(word)+1):
        part = word[:i]
        if part * (len(word)//len(part)) == word:
            result.append(part)
            break

print(result)