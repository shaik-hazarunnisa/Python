try:
    with open("logfile.txt", "r") as input_file, open("error_logs.txt", "w") as output_file:

        for line in input_file:
            if "ERROR" in line:
                output_file.write(line)

    print("Error logs written to error_logs.txt")

except FileNotFoundError:
    print("Log file not found")