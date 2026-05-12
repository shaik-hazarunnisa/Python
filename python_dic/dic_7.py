"""

7.	How can you safely access a value for key 'history' in a dictionary scores without causing an error?
Sample Input: scores = {'math': 80, 'science': 90}
Expected Output: If not present, print a custom message like 'Not found'.


"""
scores = {'math': 80, 'science': 90}
print(scores.get('history', 'Not found'))