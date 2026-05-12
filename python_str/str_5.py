
'''
5.	Count Vowels in a String Using Sets
Explanation: Find how many vowels (a, e, i, o, u) are in the string, using sets for efficiency.
Input: "education"
Expected Output: Vowels Count: 5



'''
s="education"
vowels=set("aeiou")
count=0
for ch in s:
    if ch in vowels:
        count+=1
print("Vowels Count:",count)