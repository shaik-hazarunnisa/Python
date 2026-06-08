log_levels = {
    "INFO": 0,
    "DEBUG": 0,
    "WARNING": 0,
    "ERROR": 0
}

with open("logfile.txt", "r") as file:
    for line in file:
        parts = line.strip().split()

        # Check if line has minimum expected format
        if len(parts) >= 4:
            level = parts[2]

            if level in log_levels:
                log_levels[level] += 1
        else:
            print("Invalid line skipped:", line.strip())

print("Log Level Count:")
for key, value in log_levels.items():
    print(key, ":", value)