import os


log_counts = {
    "INFO": 0,
    "WARNING": 0,
    "ERROR": 0
}


directory = "logs"   
for file_name in os.listdir(directory):
    if file_name.endswith(".log"):
        file_path = os.path.join(directory, file_name)

        with open(file_path, "r") as file:
            for line in file:
               
                for level in log_counts:
                    if level in line:
                        log_counts[level] += 1


print("Log Summary:")
print(log_counts)