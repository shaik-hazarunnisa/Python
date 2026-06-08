import argparse

parser = argparse.ArgumentParser(description="Filter logs by level and module")

parser.add_argument("log_level", help="Enter log level like ERROR, INFO")
parser.add_argument("module", help="Enter module name")

args = parser.parse_args()

with open("logfile.txt", "r") as file:
    for line in file:
        parts = line.strip().split()

        if len(parts) >= 5:
            level = parts[2]
            module = parts[3]

            if level == args.log_level and module == args.module:
                print(line.strip())