"""
30.	Count Frequency of Words in String (Short Form)
Explanation: Show how many times each word appears.
Input: "apple apple orange"
Expected Output: {'apple': 2, 'orange': 1}



"""
s="apple apple orange"
freq={}
for w in s.split():
    freq[w]=freq.get(w,0)+1
print(freq)