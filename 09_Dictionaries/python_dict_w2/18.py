d = {
    'math': {'john': 90, 'jane': 80},
    'science': {'john': 85, 'jane': 95}
}

result = {}
for subject, students in d.items():
    for student, marks in students.items():
        result.setdefault(student, {})[subject] = marks

print(result)