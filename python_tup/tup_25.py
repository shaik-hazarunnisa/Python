"""

25.	Description: Count the number of tuples where every element is divisible by a given integer K.
This builds filtering skills and strengthens logic construction for data validation.
Input: lst = [(3, 6), (9, 12, 15), (4, 8)], K = 3
Output: 2


"""
lst=[(3,6),(9,12,15),(4,8)]
K=3
count=0

for t in lst:
    if all(x%K==0 for x in t):
        count+=1

print(count)