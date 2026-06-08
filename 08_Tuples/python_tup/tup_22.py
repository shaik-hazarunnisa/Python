"""

22.	Description: Sort a list of tuples by the total number of digits across all elements in each tuple.
This requires counting the digits and sorting accordingly, which strengthens comprehension of tuple processing.
Input: lst = [(1, 2), (10, 11), (3, 44)]
Output: [(1, 2), (3, 44), (10, 11)]





"""
lst=[(1,2),(10,11),(3,44)]
lst.sort(key=lambda x:sum(len(str(n)) for n in x))
print(lst)