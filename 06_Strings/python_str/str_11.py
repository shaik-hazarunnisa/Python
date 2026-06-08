"""
11.	Check If a String is a Binary String
Explanation: Test if the string contains only '0' and '1'.
Input: "101101"
Expected Output: Is binary string: Yes

"""


s="101101"
print("Is binary string:","Yes" if set(s)<=set("01") else "No")