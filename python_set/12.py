words = ["education", "python", "sequoia"]
vowels = {"a", "e", "i", "o", "u"}

result = []
for word in words:
    if vowels.issubset(set(word)):
        result.append(word)

print(result)