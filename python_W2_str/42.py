s = "The quick brown fox jumps over the lazy dog"

alphabet = "abcdefghijklmnopqrstuvwxyz"

if all(letter in s.lower() for letter in alphabet):
    print("Is pangram: Yes")
else:
    print("Is pangram: No")
    