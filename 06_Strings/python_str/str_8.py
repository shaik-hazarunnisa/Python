
'''
8.	Find the Maximum Frequency Character
Explanation: Determine which character appears most frequently in the string.
Input: "banana"
Expected Output: Maximum frequency character: 'a'


'''
s="banana"
freq={}
for ch in s:
    freq[ch]=freq.get(ch,0)+1
max_freq=max(freq.values())
for ch in s:
    if freq[ch]==max_freq:
        print("Maximum frequency character:",repr(ch))
        break