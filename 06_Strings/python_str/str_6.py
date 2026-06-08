
'''
6.	Eliminate Duplicate Characters from a String
Explanation: Log Session a new string containing only the first occurrence of each character.
Input: "programming"
Expected Output: "progamin"



'''
s="programming"
result=""
seen=set()
for ch in s:
    if ch not in seen:
        result+=ch
        seen.add(ch)
print(result)