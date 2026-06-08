with open("log.txt", "r") as file:
    for line in file:
        parts = line.strip().split(" ", 3)

        timestamp = parts[0] + " " + parts[1]
        severity = parts[2]
        message = parts[3]

        print("Timestamp:", timestamp)
        print("Severity:", severity)
        print("Message:", message)
        print()