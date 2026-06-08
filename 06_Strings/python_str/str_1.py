
'''
1.	Check if a String is a Palindrome or Symmetrical
Explanation: A palindrome reads the same forwards and backwards (e.g., "madam"). 
A symmetrical string has matching halves.
Input: "madam"
Expected Output:
Palindrome: Yes
Symmetrical: Yes




'''
cs="madam"
mid=len(cs)//2

palindrome="Yes" if cs==cs[::-1] else "No"
symmetrical="Yes" if cs[:mid]==cs[-mid:] else "No"

print("Palindrome:",palindrome)
print("Symmetrical:",symmetrical)