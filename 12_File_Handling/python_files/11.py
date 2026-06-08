word_count = {}

try:
    with open("textfile.txt", "r") as file:
        for line in file:
            words = line.lower().split()

            for word in words:
                word = word.strip(".,!?;:\"()")

                if word in word_count:
                    word_count[word] += 1
                else:
                    word_count[word] = 1

    print(word_count)

except FileNotFoundError:
    print("File not found")