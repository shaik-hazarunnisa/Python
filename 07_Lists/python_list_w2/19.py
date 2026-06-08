result = []

for i in range(1, 21):
    if i % 2 == 0:
        result.append(i**2)
    else:
        result.append(i**3) 

print(result)