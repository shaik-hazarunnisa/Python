
'''
. . Looping Through Lists
	Log Session a list of numbers from 1 to 5.
	Use a for loop to print each number.
	Use a while loop to print each number.
	Use list comprehension to create a new list with each number squared.



'''
numbers = [1, 2, 3, 4, 5]
for num in numbers:
    print(num)
i = 0
while i < len(numbers):
    print(numbers[i])
    i += 1
squared_numbers = [num * num for num in numbers]
print(squared_numbers)