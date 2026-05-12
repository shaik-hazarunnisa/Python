from collections import Counter

marbles = ["red", "blue", "red", "green", "blue", "red"]

count = Counter(marbles)
max_freq = max(count.values())

print(max_freq)