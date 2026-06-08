with open("logfile.txt", "r") as file:
    for line in file:
        parts = line.strip().split()

        # Check proper format
        if len(parts) >= 4:
            if parts[2] == "ERROR":
                print(line.strip())