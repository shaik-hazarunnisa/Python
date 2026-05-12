'''

13.	Find the Second Largest of Three Numbers
Write an expression (no functions, no if) to get the second largest value among three numbers.
Sample Input: a = 20, b = 12, c = 18





'''


a = 20
b = 12
c = 18

second_largest = (
    a if (a > b and a < c) or (a > c and a < b)
    else b if (b > a and b < c) or (b > c and b < a)
    else c
)

print("Second largest number is:", second_largest)
