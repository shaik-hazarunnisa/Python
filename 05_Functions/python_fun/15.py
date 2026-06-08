def min_max(numbers):
    smallest = min(numbers)
    largest = max(numbers)
    return smallest, largest

small, large = min_max([8, 3, 5, 2, 10])
print("Smallest:", small)
print("Largest:", large)