import json

logs = []

with open("logfile.txt", "r") as file:
    for line in file:
        parts = line.strip().split()

        if len(parts) >= 5:
            log_entry = {
                "timestamp": parts[0] + " " + parts[1],
                "log_level": parts[2],
                "module": parts[3],
                "message": " ".join(parts[4:])
            }

            logs.append(log_entry)
        else:
            print("Invalid line skipped:", line.strip())

with open("logs.json", "w") as json_file:
    json.dump(logs, json_file, indent=4)

print("Logs converted to JSON successfully")