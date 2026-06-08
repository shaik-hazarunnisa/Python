"""

24.	Print only the subjects with marks above 60 from scores = {'math': 75, 'science': 55, 'english': 82}.
Sample Output:
math
english



"""



scores = {'math': 75, 'science': 55, 'english': 82}

for subject, marks in scores.items():
    if marks > 60:
        print(subject)