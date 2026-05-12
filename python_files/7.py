log_lines = [
    "2025-08-01 10:00:00 INFO Server started",
    "2025-08-01 10:01:00 ERROR Database failed",
    "2025-08-01 10:02:00 WARNING Memory low",
    "2025-08-01 10:03:00 INFO User login",
    "2025-08-01 10:04:00 ERROR Timeout occurred"
]

severity_dict = {}

for line in log_lines:
    parts = line.split()

    severity = parts[2]

    if severity in severity_dict:
        severity_dict[severity] += 1
    else:
        severity_dict[severity] = 1

print(severity_dict)