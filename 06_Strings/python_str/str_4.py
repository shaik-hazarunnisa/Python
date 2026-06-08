
'''
4.	Remove the i-th Character from a String
Explanation: Remove the character at a given index in a string (starting from 0).
Input: String = "Python", i = 2
Expected Output: "Pythn"


'''
s="Python"
i=2
print(s[:i]+s[i+1:])
