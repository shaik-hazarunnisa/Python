def build_score_matrix(students, subjects, scores):
    result = {}

    for i in range(len(students)):
        student_dict = {}
        
        for j in range(len(subjects)):
            student_dict[subjects[j]] = scores[i][j]
        
        result[students[i]] = student_dict

    return result


# Test
students = ['A', 'B']
subjects = ['math', 'sci']
scores = [[90, 80], [85, 95]]

print(build_score_matrix(students, subjects, scores))