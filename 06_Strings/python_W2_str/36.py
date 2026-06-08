s1 = "abcde"
s2 = "cdeab"

if len(s1) == len(s2) and s2 in (s1 + s1):
    print("Rotationally equivalent: Yes")
else:
    print("Rotationally equivalent: No")