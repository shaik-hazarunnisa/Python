s = "my_variable_name"

words = s.split("_")
result = "".join(word.capitalize() for word in words)

print(result)