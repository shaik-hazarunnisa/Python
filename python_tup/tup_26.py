"""

26.	Description: From a list of tuples, keep only those where all numbers are positive.
Filtering based on condition is commonly used for cleaning or selecting data.
Input: lst = [(1, 2), (-3, 4), (5, 6)]
Output: [(1, 2), (5, 6)]


"""
lst=[(1,2),(-3,4),(5,6)]
lst=[t for t in lst if all(x>0 for x in t)]
print(lst)