'''
15.	Enter two analog readings. Print "Match" if they are within 5 units of each other, "No Match" otherwise.
Input: 98, 101
Output: Match



'''
a = 98
b = 101

if abs(a - b) <= 5:
    print("Match")
else:
    print("No Match")