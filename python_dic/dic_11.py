"""

11.	Increase every salary in salaries = {'A': 20000, 'B': 30000} by 10%.
Sample Output: {'A': 22000.0, 'B': 33000.0}

"""



salaries = {'A': 20000, 'B': 30000}

for k in salaries:
    salaries[k] *= 1.10

print(salaries)