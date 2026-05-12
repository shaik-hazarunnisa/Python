def string_stats(s):
    vowels = 0
    consonants = 0
    digits = 0
    for ch in s:
        if ch.isdigit():
            digits += 1
        elif ch.lower() in "aeiou":
            vowels += 1
        elif ch.isalpha():
            consonants += 1
    return (vowels, consonants, digits)

print(string_stats("Hello123"))