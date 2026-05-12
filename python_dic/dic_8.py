"""

8.	Print all subjects and marks from this dictionary: student = {'math': 90, 
'english': 88, 'science': 92}.
Sample Output:
math 90
english 88
science 92


"""
student = {'math': 90, 'english': 88, 'science': 92}

for subject, marks in student.items():
    print(subject, marks)