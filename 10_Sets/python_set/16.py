A = {"abc", "defg", "xyz"}
B = {"mnopq", "rstuv", "wxyz"}

alphabet = set("abcdefghijklmnopqrstuvwxyz")

for a in A:
    for b in B:
        if set(a + b) == alphabet:
            print(a, b)