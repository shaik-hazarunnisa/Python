import re

password = "MyPass123@"

if (len(password) >= 8 and
    re.search("[A-Z]", password) and
    re.search("[a-z]", password) and
    re.search("[0-9]", password) and
    re.search("[@#$%^&*!]", password)):
    print("Valid password: Yes")
else:
    print("Valid password: No")