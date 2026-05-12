'''
10.	Given three sensor readings, print "Majority High" if at least two readings are above a threshold (e.g., 50), otherwise "Majority Low".
Input: 40, 65, 70
Output: Majority High


'''
s1, s2, s3 = 40, 65, 70
threshold = 50

count_high = 0

if s1 > threshold:
    count_high += 1
if s2 > threshold:
    count_high += 1
if s3 > threshold:
    count_high += 1

if count_high >= 2:
    print("Majority High")
else:
    print("Majority Low")