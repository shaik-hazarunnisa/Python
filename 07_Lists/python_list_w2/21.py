def reverse_from_position(lst, pos):
    return lst[:pos] + lst[:pos-1:-1]

data = [1, 2, 3, 4, 5, 6]
position = 3

result = reverse_from_position(data, position)
print(result)