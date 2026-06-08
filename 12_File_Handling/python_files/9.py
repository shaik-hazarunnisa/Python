import argparse

parser = argparse.ArgumentParser()

parser.add_argument("filename")
parser.add_argument("search_term")

args = parser.parse_args()

with open(args.filename, "r") as file:
    for line in file:
        if args.search_term in line:
            print(line.strip())