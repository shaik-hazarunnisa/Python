import re

pattern = r"(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2})\s+(INFO|DEBUG|WARNING|ERROR)\s+(.*)"

try:
    with open("logfile.txt", "r") as file:
        for line in file:
            match = re.search(pattern, line)

            if match:
                timestamp = match.group(1)
                severity = match.group(2)
                message = match.group(3)

                print("Timestamp:", timestamp)
                print("Severity:", severity)
                print("Message:", message)
                print()
            else:
                print("Invalid log line:", line.strip())

except FileNotFoundError:
    print("Log file not found")