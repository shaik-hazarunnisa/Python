"""

19.	Description: Identify and print elements that occur more than once in a tuple.
Spotting duplicates in sequences is common in data cleaning and interviews.
Input: t = (2, 4, 6, 2, 8, 4, 6, 2)
Output: 2, 4, 6


"""
t=(2,4,6,2,8,4,6,2)
seen=set()
dup=[]
for x in t:
    if x in seen and x not in dup:
        dup.append(x)
    seen.add(x)
print(", ".join(map(str,dup)))