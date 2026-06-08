"""

24.	Description: Remove all empty tuples from a list of tuples and print the cleaned list.
This is useful for sanitizing input data before processing.
Input: lst = [(), (), ('a', 'b'), ('c',)]
Output: [('a', 'b'), ('c',)]


"""
lst=[(),(),('a','b'),('c',)]
lst=[t for t in lst if t]
print(lst)