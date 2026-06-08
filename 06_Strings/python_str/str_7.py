
'''
7.	Identify the Least Frequent Character in a String
Explanation: Find the character(s) that occur(s) the fewest times in a string.
Input: "statistics"
Expected Output: Least frequent character: 'a'

'''
s="statistics"
freq={}
for ch in s:
    freq[ch]=freq.get(ch,0)+1
least=min(freq.values())
for ch in s:
    if freq[ch]==least:
        print("Least frequent character:",repr(ch))
        break