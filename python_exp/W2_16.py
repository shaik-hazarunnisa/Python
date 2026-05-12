'''

16.	Find the Sign of a Number as -1, 0, or 1 (Using Only Expressions)
Write a single expression that gives -1 for negative numbers, 0 for zero, and 1 for positive numbers.
Sample Input: n = -56


'''



n = -56
sign = (n > 0) - (n < 0)
print(sign)
