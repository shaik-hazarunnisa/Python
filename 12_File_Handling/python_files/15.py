import argparse

parser = argparse.ArgumentParser()

parser.add_argument("filename", help="Enter log file name")
parser.add_argument("search_term", help="Enter word to search")

args = parser.parse_args()

try:
    with open(args.filename, "r") as file:
        lines = file.readlines()

        filtered = [line.strip() for line in lines if args.search_term in line]

        print("Matching Results:")
        for line in filtered:
            print(line)

except FileNotFoundError:
    print("File not found")