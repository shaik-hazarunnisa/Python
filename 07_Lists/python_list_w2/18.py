data = [(1, 'a'), (2, 'b'), (3, 'c')]

numbers, letters = zip(*data)

# Convert tuples to lists
numbers = list(numbers)
letters = list(letters)

print(numbers, letters)