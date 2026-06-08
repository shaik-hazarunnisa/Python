"""

4.	Count the frequency of each letter in the string "apple", store results in a dictionary, and print it.
Sample Input: "apple"
Sample Output: {'a': 1, 'p': 2, 'l': 1, 'e': 1}

"""
s="apple"
freq={}
for ch in s:
    freq[ch]=freq.get(ch,0)+1
print(freq)