import random

length = 8

result = "".join(random.choice("01") for _ in range(length))

print(result)