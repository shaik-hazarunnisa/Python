import string

s = "Hello, world! How are you?"

result = "".join(ch for ch in s if ch not in string.punctuation)

print(result)