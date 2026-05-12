friends_colors = [
    ["red", "blue"],
    ["green", "red"],
    ["yellow", "blue"]
]

result = set()
for colors in friends_colors:
    result = result.union(colors)

print(result)