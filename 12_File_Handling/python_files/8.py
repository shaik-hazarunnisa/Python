log_lines = [
    "2025-08-01 10:00:00 INFO Server started",
    "2025-08-01 10:01:00 ERROR Database failed",
    "2025-08-01 10:02:00 WARNING Memory low",
    "2025-08-01 10:03:00 ERROR Connection timeout"
]

error_messages = [
    line.split(" ", 3)[3]
    for line in log_lines
    if "ERROR" in line
]

print(error_messages)