
'''
9.	Check if a String Contains Special Characters
Explanation: Check if the string contains characters other than letters or numbers.
Input: "Hello@123"
Expected Output: Contains special character: Yes


'''
s="Hello@123"
print("Contains special character:","Yes" if not s.isalnum() else "No")