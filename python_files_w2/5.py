with open("logfile.txt", "r") as file:
    line_number = 0

    for line in file:
        line_number += 1

        try:
            parts = line.strip().split()

            if len(parts) < 5:
                raise ValueError("Invalid log format")

            timestamp = parts[0] + " " + parts[1]
            log_level = parts[2]
            module = parts[3]
            message = " ".join(parts[4:])

        except Exception as e:
            print(f"Warning: Invalid format at line {line_number}")
            print("Line Content:", line.strip())