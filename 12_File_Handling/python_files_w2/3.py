def parse_logs(filename):
    log_list = []

    with open(filename, "r") as file:
        for line in file:
            parts = line.strip().split()

            if len(parts) >= 5:
                log_dict = {
                    "timestamp": parts[0] + " " + parts[1],
                    "log_level": parts[2],
                    "module": parts[3],
                    "message": " ".join(parts[4:])
                }

                log_list.append(log_dict)
            else:
                print("Invalid format:", line.strip())

    return log_list

logs = parse_logs("logfile.txt")

for log in logs:
    print(log)