"""
12.	Find Close Matches for a String in a List
Explanation: Find list entries that are similar to the given word (helpful for typo correction).
Input: Target = "apple", List = ["apply", "apples", "ape", "maple"]
Expected Output: Close matches: ['apply', 'apples']

"""


from difflib import get_close_matches

target="apple"
words=["apply","apples","ape","maple"]

matches=get_close_matches(target,words,cutoff=0.6)
print("Close matches:",matches)
