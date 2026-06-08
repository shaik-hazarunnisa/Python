"""

26.	Show what happens when you do b = a with a = {'x': [1, 2]} and then modify 
b['x']. What happens to a?


"""

a = {'x': [1, 2]}
b = a

b['x'].append(3)

print("a:", a)
print("b:", b)