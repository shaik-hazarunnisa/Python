def parse_log_line(line):
    parts = line.strip().split()

    if len(parts) >= 5:
        return {
            "timestamp": parts[0] + " " + parts[1],
            "severity": parts[2],
            "message": " ".join(parts[4:])
        }

    return None


def read_logs(filename):
    logs = []

    with open(filename, "r") as file:
        for line in file:
            log = parse_log_line(line)

            if log:
                logs.append(log)

    return logs


def group_by_severity(logs):
    grouped = {}

    for log in logs:
        severity = log["severity"]

        if severity not in grouped:
            grouped[severity] = []

        grouped[severity].append(log)
        print(item)