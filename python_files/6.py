def read_log_file(filename):
    with open(filename, "r") as file:
        return file.readlines()


def parse_log_line(line):
    parts = line.strip().split(" ", 3)

    timestamp = parts[0] + " " + parts[1]
    severity = parts[2]
    message = parts[3]

    return timestamp, severity, message


def filter_by_severity(lines, level):
    filtered_lines = []

    for line in lines:
        if level in line:
            filtered_lines.append(line)

    return filtered_lines


def display_logs(lines):
    for line in lines:
        timestamp, severity, message = parse_log_line(line)

        print("Timestamp:", timestamp)
        print("Severity:", severity)
        print("Message:", message)
        print()


lines = read_log_file("log.txt")

error_lines = filter_by_severity(lines, "ERROR")

display_logs(error_lines)