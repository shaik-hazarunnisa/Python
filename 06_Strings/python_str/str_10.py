
'''
10.	Generate Random Strings Until a Target String is Formed
Explanation: Keep generating random strings until you produce the target string.
Input: Target = "abc"
Expected Output: Randomly generated 'abc' after N attempts (N will vary)


'''
import random
import string

target="abc"
chars=string.ascii_lowercase
attempts=0

while True:
    attempts+=1
    generated="".join(random.choice(chars) for _ in range(len(target)))
    if generated==target:
        print(f"Randomly generated '{target}' after {attempts} attempts")
        break