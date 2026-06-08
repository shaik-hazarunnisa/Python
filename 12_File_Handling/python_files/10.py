def parse_log_line(line):
    parts = line.strip().split(" ", 3)

    timestamp = parts[0] + " " + parts[1]
    severity = parts[2]
    message = parts[3]

    return timestamp, severity, message