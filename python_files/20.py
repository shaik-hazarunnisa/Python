import csv
import json

csv_file = "data.csv"
json_file = "output.json"

data = []

with open(csv_file, "r") as file:
    csv_reader = csv.DictReader(file)

    for row in csv_reader:
        data.append(row)

with open(json_file, "w") as file:
    json.dump(data, file, indent=4)

print("CSV converted to JSON successfully!")