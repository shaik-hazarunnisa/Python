"""
15.	Generate All Permutations of a String
Explanation: List all possible ways to rearrange the characters.
Input: "abc"
Expected Output: ['abc', 'acb', 'bac', 'bca', 'cab', 'cba']


"""
from itertools import permutations

s="abc"
result=["".join(p) for p in permutations(s)]
print(result)