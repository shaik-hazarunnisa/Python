'''

14.	Toggle a Specific Bit in an Integer
Given a number and a bit position, write an expression to toggle (flip) that bit.
Sample Input: n = 12, bit_position = 2





'''


n = 12
bit_position = 2

result = n ^ (1 << bit_position)
print("Result after toggling bit:", result)
