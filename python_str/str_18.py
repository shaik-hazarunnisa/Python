"""
18.	Print the Middle Character of a String
Explanation: Display the character(s) at the center of the string.
Input: "python"
Expected Output: Middle character: 't' and 'h'

"""
s="python"
mid=len(s)//2
print("Middle character:",repr(s[mid-1]),"and",repr(s[mid]))