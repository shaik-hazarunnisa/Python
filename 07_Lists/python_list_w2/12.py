nested = [[1, 2], [3, 4], [5, 6]]

list_l =[]

for sublist in nested:
    for item in sublist:
        list_l.append(item)

print("list:", list_l)