words = ['listen', 'silent', 'enlist', 'hello', 'ohlle']

result = {}
for word in words:
    key = ''.join(sorted(word))
    result.setdefault(key, []).append(word)

print(list(result.values()))