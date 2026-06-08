"""

14.	Add a key 'status' with value 'active' to user = {'name': 'Riya'} only if it doesn’t exist.

"""



user = {'name': 'Riya'}
user.setdefault('status', 'active')
print(user)