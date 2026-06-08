"""
29.	Minimum Rotations to Get the Original String
Explanation: Count the rotations needed for a string to return to its original form.
Input: "abcde"
Expected Output: 5


"""
s="abcde"
rotated=s
count=0

while True:
    rotated=rotated[1:]+rotated[0]
    count+=1
    if rotated==s:
        break

print(count)