def largest_anagram_subset(words):
    anagram_groups = {}

    for word in words:
        key = ''.join(sorted(word))
        
        if key in anagram_groups:
            anagram_groups[key].append(word)
        else:
            anagram_groups[key] = [word]

    max_size = 0
    for group in anagram_groups.values():
        if len(group) > max_size:
            max_size = len(group)

    return max_size
words = ['bat', 'tab', 'eat', 'tea', 'tan', 'nat']
print(largest_anagram_subset(words))