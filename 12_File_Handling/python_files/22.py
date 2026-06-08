import re

log_file = "sample.log"

keyword = "ERROR"
start_time = "10:00:00"
end_time = "12:00:00"

pattern = r"(\d{2}:\d{2}:\d{2})\s-\s(\w+)\s-\s(.*)"

with open(log_file, "r") as file:
    print("Filtered Logs:\n")

    for line in file:
        match = re.search(pattern, line)

        if match:
            log_time = match.group(1)
            log_level = match.group(2)
            message = match.group(3)

            if start_time <= log_time <= end_time and keyword in message:
                print(line.strip())