'''

19.	Find the Difference Between the Largest and Smallest of Three Numbers (Using Only Expressions)
Write an expression to find the difference between the largest and the smallest of three numbers.
Sample Input: a = 8, b = 27, c = 14



'''
a = 8
b = 27
c = 14

difference = (
    (a if a > b and a > c else b if b > c else c)
    - (a if a < b and a < c else b if b < c else c)
)

print("Difference:", difference)
