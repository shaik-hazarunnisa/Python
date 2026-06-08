lst = ["applebanana", "apple", "banana", "applebananacherry"]
subs = ["apple", "banana"]

result = []

for word in lst:
    if all(sub in word for sub in subs):
        result.append(word)

print(result)